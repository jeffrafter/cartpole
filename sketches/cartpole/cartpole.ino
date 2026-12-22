#include <Wire.h>
#include <FastAccelStepper.h>
#include "esp_timer.h"
#include <CartpolePolicy.h>
#include "RailMap.h"

const int LED_PIN = 2;

// Limit switches
const int LIMIT_PIN_1 = 27;  // Right
const int LIMIT_PIN_2 = 13;  // Left
const int LIMIT_DEBOUNCE = 25;

// Angle sensor
const int AS5600_ADDR = 0x36;
const int AS5600_SDA_PIN = 23;
const int AS5600_SCL_PIN = 22;
const int RAW_ANGLE_HIGH_BYTE = 0x0C;

// This assumes that the DIR pin is set so that RAW goes negative as the pole rotates counter clockwise
const int ANGLE_SIGN = -1;
const int ANGLE_EVERY_MS = 5;


const float UPRIGHT_TRIM = -6.0f;

// PID constants (RUNTIME-TUNABLE)
volatile float K_P  = 0.09f;
volatile float K_I  = 2.00f; // 2.00
volatile float K_D  = 0.00f;
volatile float BIAS = 0.00f;

// const int DIV_PER_STEP = 1; // Full step
const int DIV_PER_STEP = 16; // Microsteps
volatile float K_TH = 3280.0f * DIV_PER_STEP;   // steps/s² per degree
volatile float K_OM = 790.0f * DIV_PER_STEP;   // steps/s² per deg/s
volatile float K_X  = 1.5f; // steps/s² per step
volatile float K_V  = 9.0f; // steps/s² per step/s
const float MAX_CONTROL_ACCEL = 25000.0f * DIV_PER_STEP;
const uint32_t STP_MAX_SPEED     = 3200 * DIV_PER_STEP;
const uint32_t STP_ACCELERATION  = 60000 * DIV_PER_STEP;
const uint16_t STP_STEPS_PER_ROT = 200 * DIV_PER_STEP;
const float MAX_ACCEL_STEP = 10000.0f  * DIV_PER_STEP; // per 5 ms tick → full swing in ~25 ms
const float SOFT_MARGIN = 125.0f * DIV_PER_STEP;
const int HOMING_SPEED = 1000 * DIV_PER_STEP;
const int HOMING_ACCEL = 1000 * DIV_PER_STEP;

// Fixed setpoint & circular guard (± window around setpoint)
const float GUARD_HALF_WIDTH = 20.0f;

// Safety
const float MAX_STEPPER_ABS_DEG = 360.0f;   // electrical travel guard
const float MOVE_DEG_CLAMP  = 20.0f;
const float INTEGRAL_CLAMP  = 2000.0f;
const int ANGLE_READ_STALL_MAX_MS = 40;

// Stepper
const int DIR_PIN = 18;
const int STEP_PIN = 19;
const int ENABLE_PIN = 21;
const int MS1 = 17;
const int MS2 = 16;
const int MS3 = 4;

const float FAKE_DOWN_RAW = RailMap::uprightRaw(0) - 2048.0f;

const char RESET_COMMAND = 'r';
const char HOME_COMMAND = 'h';
const char CONTROL_COMMAND = 'b';

const int MODE_START = 0;
const int MODE_RESET = 1;
const int MODE_HOMING_RIGHT = 2;
const int MODE_HOMING_LEFT = 3;
const int MODE_HOMING = 4;
const int MODE_READY = 5;
const int MODE_CONTROL = 6;
const int MODE_ERROR = 99;

volatile int mode = 0;
int speed = 0;
int dest = -1;
int width = 0;
bool home = false;

int limitPin1Count = 0;
int limitPin2Count = 0;

unsigned long last = 0;
unsigned long loops = 0;
float integral = 0.0f;
float prevError = 0.0f;
bool firstTick = false;

float thetaEst = 0.0f;
float omegaEst = 0.0f;
const float AB_ALPHA = 0.2f;   // how much to trust a new angle reading
const float AB_BETA  = 0.02f;  // how much a surprise changes the speed estimate
float accelCmd = 0.0f;

uint16_t rawAngle = 0;
float degrees = 0;
unsigned long lastAngleMs = 0;
unsigned long lastGoodAngleMs = 0;

int downRaw = -1;

FastAccelStepperEngine engine;
FastAccelStepper *stepper = NULL;
cartpole::Policy policy(true);  // Includes swing-up and recovery.
constexpr double METERS_PER_PULSE = cartpole::params::pulse;
static_assert(STP_STEPS_PER_ROT * METERS_PER_PULSE > 0.039999 &&
              STP_STEPS_PER_ROT * METERS_PER_PULSE < 0.040001,
              "Policy must match the 20T, 2 mm pitch drive and microsteps");
static_assert(ANGLE_EVERY_MS == cartpole::params::dt * 1000,
              "Policy and sensor periods must match");

volatile bool angleStalled = false;
volatile int limitTrippedPin = 0;
const uint8_t LIMIT_TIMER_DEBOUNCE = 3;   // consecutive 1 ms samples
uint8_t limit1Count = 0, limit2Count = 0;
esp_timer_handle_t limitTimer;

void pollLimits(void*) {
  limit1Count = (digitalRead(LIMIT_PIN_1) == LOW) ? (limit1Count < 255 ? limit1Count + 1 : 255) : 0;
  limit2Count = (digitalRead(LIMIT_PIN_2) == LOW) ? (limit2Count < 255 ? limit2Count + 1 : 255) : 0;

  if (mode != MODE_CONTROL || limitTrippedPin != 0) return;
  if (limit1Count >= LIMIT_TIMER_DEBOUNCE) {
    stepper->forceStop();
    limitTrippedPin = 1;
  } else if (limit2Count >= LIMIT_TIMER_DEBOUNCE) {
    stepper->forceStop();
    limitTrippedPin = 2;
  }

  if (mode == MODE_CONTROL && !angleStalled && millis() - lastGoodAngleMs > ANGLE_READ_STALL_MAX_MS) {
    stepper->forceStop();
    angleStalled = true;
  }
}

void setup() {
  digitalWrite(ENABLE_PIN, HIGH);  // Motor disabled

  pinMode(LIMIT_PIN_1, INPUT_PULLUP);
  pinMode(LIMIT_PIN_2, INPUT_PULLUP);
  pinMode(LED_PIN, OUTPUT);
  pinMode(DIR_PIN, OUTPUT);
  pinMode(STEP_PIN, OUTPUT);
  pinMode(ENABLE_PIN, OUTPUT);
  pinMode(MS1, OUTPUT);
  pinMode(MS2, OUTPUT);
  pinMode(MS3, OUTPUT);

  Serial.begin(115200);

  Wire.begin(AS5600_SDA_PIN, AS5600_SCL_PIN);
  Wire.setClock(100000);   // shorter transactions, less time exposed to noise
  Wire.setTimeOut(38);      // ms; give up instead of hanging

  // Microstep?
  if (DIV_PER_STEP == 16) {
    digitalWrite(MS1, HIGH);
    digitalWrite(MS2, HIGH);
    digitalWrite(MS3, HIGH);
  }

  engine.init();
  stepper = engine.stepperConnectToPin(STEP_PIN);
  stepper->setDirectionPin(DIR_PIN, false);  // false: DIR LOW counts up, so right = +
  stepper->setEnablePin(ENABLE_PIN);         // active-low, matches the A4988
  stepper->setAutoEnable(false);             // you control EN; no flicker

  esp_timer_create_args_t args = {};
  args.callback = &pollLimits;
  args.name = "limits";
  esp_timer_create(&args, &limitTimer);
  esp_timer_start_periodic(limitTimer, 1000);   // µs

  // Wait 2 seconds
  delay(2000);
}

inline long roundLong(float x){ return (x >= 0.0f) ? (long)(x + 0.5f) : (long)(x - 0.5f); }
inline long degToSteps(float deg){ const float s_per_deg=(float)(STP_STEPS_PER_ROT)/360.0f; return roundLong(s_per_deg*deg); }
inline float stepsToDeg(long s){ const float deg_per_step=360.0f/(float)(STP_STEPS_PER_ROT); return (float)s*deg_per_step; }
inline float shortestAngleError(float sp, float pv){
  // pv provided already wrapped [0,360)
  float e = sp - pv;
  while (e > 180.0f)   e -= 360.0f;
  while (e <= -180.0f) e += 360.0f;
  return e;
}


int checkLimits() {
  if (mode == MODE_ERROR) return 0;

  const int hitLimit1 = digitalRead(LIMIT_PIN_1) == LOW;
  const int hitLimit2 = digitalRead(LIMIT_PIN_2) == LOW;

  if (hitLimit1) {
    limitPin1Count++;
  } else {
    limitPin1Count = 0;
  }

  if (hitLimit2) {
    limitPin2Count++;
  } else {
    limitPin2Count = 0;
  }


  if (limitPin1Count == LIMIT_DEBOUNCE) {
    Serial.println("Limit 1 hit");
    return 1;
  }

  if (limitPin2Count == LIMIT_DEBOUNCE) {
    Serial.println("Limit 2 hit");
    return 2;
  }


  return 0;
}

int readCommand() {
  if (Serial.available() > 0) {
    int value = Serial.read();

    if (value == RESET_COMMAND) {
      Serial.println("Resetting");
      mode = MODE_RESET;

      if (home) {
        stepper->moveTo(0);
        Serial.println("Home");
        return RESET_COMMAND;
      }

      reset();
      return RESET_COMMAND;
    }

    if (value == HOME_COMMAND) {
      Serial.println("Homing");

      readAngle();
      if (downRaw == -1) downRaw = rawAngle;
      Serial.println(String("Down: ") + downRaw);

      home = false;
      reset();
      start();

      stepper->setSpeedInHz(HOMING_SPEED);
      stepper->setAcceleration(HOMING_ACCEL);            // steps/s², about 0.25 s to full speed
      stepper->runForward();
      mode = MODE_HOMING_RIGHT;

      return HOME_COMMAND;
    }

    if (value == CONTROL_COMMAND) {
      if (!home || width / 2 <= SOFT_MARGIN || mode == MODE_ERROR ||
          mode == MODE_CONTROL || stepper->isRunning()) {
        Serial.println("Control requires a valid home and stationary cart");
        return -1;
      }
      Serial.println("Starting policy with swing-up and recovery");
      policy.reset();
      start();
      integral = 0;
      prevError = 0;
      firstTick = true;
      last = micros();
      lastGoodAngleMs = millis();
      limitTrippedPin = 0;
      angleStalled = false;
      accelCmd = 0;
      stepper->setSpeedInHz(STP_MAX_SPEED);
      stepper->setAcceleration(STP_ACCELERATION);

      mode = MODE_CONTROL;
      return CONTROL_COMMAND;
    }
  }

  return 0;
}

bool readAngle() {
  // Only read the angle every N milliseconds because it is a slow operation
  if ((millis() - lastAngleMs) < ANGLE_EVERY_MS) return false;
  lastAngleMs = millis();

  unsigned long t0 = micros();
  Wire.beginTransmission(AS5600_ADDR);
  Wire.write(RAW_ANGLE_HIGH_BYTE);  // RAW ANGLE high byte

  Wire.endTransmission(false);
  Wire.requestFrom(AS5600_ADDR, 2);
  unsigned long dt = micros() - t0;
  if (dt > 10000) Serial.printf("I2C slow: %lu us\n", dt);

  if (Wire.available() < 2) {
    Serial.println("Available < 2");
    return 0;
  }

  uint16_t high = Wire.read();
  uint16_t low = Wire.read();
  rawAngle = ((high << 8) | low) & 0x0FFF;
  // if (downRaw == -1) return false;
  // float rel = ANGLE_SIGN * (rawAngle - downRaw) * 360.0f / 4096.0f;   // 0 = hanging, 180 = upright
  float rel = ANGLE_SIGN * (rawAngle - FAKE_DOWN_RAW) * 360.0f / 4096.0f;   // 0 = hanging, 180 = upright
  if (rel < 0) rel += 360.0f;
  degrees = rel;

  // Serial.print("Raw: ");
  // Serial.print(raw);

  // Serial.print("   Angle: ");
  // Serial.print(degrees, 2);

  // Serial.println(" deg");

  lastGoodAngleMs = millis();
  return true;
}

void reset() {
  // digitalWrite(ENABLE_PIN, HIGH);  // Motor disabled
  stepper->forceStopAndNewPosition(0);
  stepper->disableOutputs();
  Serial.println("Reset");
  speed = 0;
  dest = -1;
}

void start() {
  Serial.println("Start");
  // digitalWrite(ENABLE_PIN, LOW);  // Motor enabled
  stepper->enableOutputs();
  speed = 1;
}

void stopPolicy(const char *reason) {
  stepper->forceStop();
  mode = MODE_ERROR;
  home = false;
  Serial.println(reason);
}

void loop() {
  loops++;

  // Find now in us
  unsigned long now = micros();
  // Find the interval in seconds
  float interval = (now - last) / 1000000.0f;

  const int limit = checkLimits();

  if (readCommand()) {
    return;
  }

  // Moving right, hit the right stop
  if (mode == MODE_HOMING_RIGHT && limit == 1) {
    width = 0;
    stepper->forceStopAndNewPosition(0);
    stepper->runBackward();
    mode = MODE_HOMING_LEFT;
    return;
  }

  // Moving left, hit the left stop
  if (mode == MODE_HOMING_LEFT && limit == 2) {
    width = -stepper->getCurrentPosition();
    Serial.println(String("Width: ") + width);
    stepper->forceStopAndNewPosition(0);
    stepper->moveTo(width / 2);
    mode = MODE_HOMING;
    dest = width / 2;
    return;
  }

  // Handle homing
  if (mode == MODE_HOMING && !stepper->isRunning()) {
    if (limit > 0) {
      stepper->forceStop();
      mode = MODE_ERROR;
      return;
    }
    stepper->setCurrentPosition(0);
    Serial.println("Home");
    home = true;
    mode = MODE_READY;
    reset();
  }

  if (mode == MODE_RESET && !stepper->isRunning()) {
    // Reset cannot establish a reference after a fault or before homing.
    Serial.println(home ? "Home" : "Home required");
    mode = MODE_READY;
    reset();
//           stepper->forceStop();

  }

  if (mode == MODE_CONTROL) {
    if (limitTrippedPin || limit > 0) {
      stopPolicy("Stopped: limit switch");
      return;
    }
    // Enforce actual homed travel independently of the exported model.
    if (labs(stepper->getCurrentPosition()) >= width / 2 - SOFT_MARGIN) {
      stopPolicy("Stopped: soft travel limit");
      return;
    }
    if (angleStalled || millis() - lastGoodAngleMs > 20) {
      stopPolicy("Stopped: angle stalled");
      return;
    }

    if (!readAngle()) return;
    if (interval <= 0.0f) return;
    last = now;

    long  x = stepper->getCurrentPosition(); // 0 = center after homing
    float v = stepper->getCurrentSpeedInMilliHz() / 1000.0f;
    float theta = RailMap::errorDeg(x, rawAngle) - UPRIGHT_TRIM * (360.0f / 4096.0f);
    if (firstTick) {
      firstTick = false;
      thetaEst = theta;
      omegaEst = 0;
      return;
    }
    // Keep the estimate continuous across the +/-180 degree hanging seam.
    const float pred = thetaEst + omegaEst * interval;
    const float residual = remainderf(theta - pred, 360.0f);
    thetaEst = pred + AB_ALPHA * residual;
    omegaEst += (AB_BETA / interval) * residual;

    // Positive original lean error commands rightward acceleration.
    // Track tilt and AS5600 direction were already applied above.
    const auto result = policy.step({
      x * METERS_PER_PULSE, v * METERS_PER_PULSE,
      PI + thetaEst * DEG_TO_RAD, omegaEst * DEG_TO_RAD
    });
    if (result.phase == cartpole::Phase::Stop || !isfinite(result.acceleration)) {
      stopPolicy("Stopped: policy rejected state");
      return;
    }

    // A zero acceleration command would coast. Check faults again after I2C.
    if (limitTrippedPin || angleStalled ||
        labs(stepper->getCurrentPosition()) >= width / 2 - SOFT_MARGIN) {
      stopPolicy("Stopped: control interlock");
      return;
    }
    const double requested = result.acceleration / METERS_PER_PULSE;
    accelCmd = constrain(requested, -MAX_CONTROL_ACCEL, MAX_CONTROL_ACCEL);
    stepper->moveByAcceleration(lround(accelCmd), true);

    if (loops % 20 == 0) {
      Serial.printf("ang:%.1f theta:%.1f omega:%.1f x:%ld v:%.1f accel:%.1f\n", degrees,
        thetaEst, omegaEst, x, v, accelCmd);
    }
  }
}
