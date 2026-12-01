#include <Wire.h>
#include <FastAccelStepper.h>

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
const int ANGLE_SIGN = 1;
const int ANGLE_EVERY_MS = 5;

// Stepper
const int DIR_PIN = 18;
const int STEP_PIN = 19;
const int ENABLE_PIN = 21;
// const int MS1 = D6;
// const int MS2 = D5;
// const int MS3 = D4;

const uint32_t STP_MAX_SPEED     = 30000;
const uint32_t STP_ACCELERATION  = 60000;
const uint16_t STP_STEPS_PER_ROT = 200;
const float    MAX_STEPPER_ABS_DEG = 360.0f;   // electrical travel guard
const int DIV_PER_STEP = 16;

const float HOME_ANGLE = 60.29;
const int HOME_RAW = 686;

const char RESET_COMMAND = 'r';
const char HOME_COMMAND = 'h';

const int MODE_START = 0;
const int MODE_RESET = 1;
const int MODE_HOMING_RIGHT = 2;
const int MODE_HOMING_LEFT = 3;
const int MODE_HOMING = 4;
const int MODE_READY = 5;
const int MODE_ERROR = 99;


int mode = 0;
int speed = 0;
int dest = -1;
int width = 0;

int limitPin1Count = 0;
int limitPin2Count = 0;

unsigned long last = 0;
unsigned long loops = 0;

uint16_t rawAngle = 0;
float degrees = 0;
unsigned long lastAngleMs = 0;

int down_raw = -1;

FastAccelStepperEngine engine;
FastAccelStepper *stepper = NULL;

void setup() {
  digitalWrite(ENABLE_PIN, HIGH);  // Motor disabled

  pinMode(LIMIT_PIN_1, INPUT_PULLUP);
  pinMode(LIMIT_PIN_2, INPUT_PULLUP);
  pinMode(LED_PIN, OUTPUT);
  pinMode(DIR_PIN, OUTPUT);
  pinMode(STEP_PIN, OUTPUT);
  pinMode(ENABLE_PIN, OUTPUT);

  Serial.begin(115200);

  Wire.begin(AS5600_SDA_PIN, AS5600_SCL_PIN);

  // digitalWrite(MS1,HIGH);
  // digitalWrite(MS2,HIGH);
  // digitalWrite(MS3,HIGH);

  engine.init();
  stepper = engine.stepperConnectToPin(STEP_PIN);
  stepper->setDirectionPin(DIR_PIN, false);  // false: DIR LOW counts up, so right = +
  stepper->setEnablePin(ENABLE_PIN);         // active-low, matches the A4988
  stepper->setAutoEnable(false);             // you control EN; no flicker
  stepper->setSpeedInHz(1000);               // same as STEP_DELAY = 1000
  stepper->setAcceleration(4000);            // steps/s², about 0.25 s to full speed

  // Wait 2 seconds
  delay(2000);
}

inline long roundLong(float x){ return (x >= 0.0f) ? (long)(x + 0.5f) : (long)(x - 0.5f); }
inline long degToSteps(float deg){ const float s_per_deg=(float)(DIV_PER_STEP*STP_STEPS_PER_ROT)/360.0f; return roundLong(s_per_deg*deg); }
inline float stepsToDeg(long s){ const float deg_per_step=360.0f/(float)(DIV_PER_STEP*STP_STEPS_PER_ROT); return (float)s*deg_per_step; }

int checkLimits() {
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
      reset();

      return RESET_COMMAND;
    }

    if (value == HOME_COMMAND) {
      Serial.println("Homing");
      reset();
      start();

      stepper->runForward();
      mode = MODE_HOMING_RIGHT;

      return HOME_COMMAND;
    }
  }

  return 0;
}

bool readAngle() {
  // Only read the angle every N milliseconds because it is a slow operation
  if ((millis() - lastAngleMs) < ANGLE_EVERY_MS) return false;
  lastAngleMs = millis();

  Wire.beginTransmission(AS5600_ADDR);
  Wire.write(RAW_ANGLE_HIGH_BYTE);  // RAW ANGLE high byte

  Wire.endTransmission(false);
  Wire.requestFrom(AS5600_ADDR, 2);

  if (Wire.available() < 2) {
    Serial.println("Available < 2");
    return 0;
  }

  uint16_t high = Wire.read();
  uint16_t low = Wire.read();
  rawAngle = ((high << 8) | low) & 0x0FFF;
  degrees = rawAngle * 360.0 / 4096.0;

  // Serial.print("Raw: ");
  // Serial.print(raw);

  // Serial.print("   Angle: ");
  // Serial.print(degrees, 2);

  // Serial.println(" deg");

  return true;
}

void reset() {
  // digitalWrite(ENABLE_PIN, HIGH);  // Motor disabled
  stepper->forceStopAndNewPosition(0);
  stepper->disableOutputs();
  Serial.println("Reset");
  mode = MODE_RESET;
  speed = 0;
  dest = -1;
}

void start() {
  Serial.println("Start");
  // digitalWrite(ENABLE_PIN, LOW);  // Motor enabled
  stepper->enableOutputs();
  last = micros();
  speed = 1;
}

void loop() {
  loops++;

  const int limit = checkLimits();

  if (readCommand()) {
    return;
  }

  if (mode == MODE_READY) {
    readAngle();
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
    mode = MODE_READY;
    reset();
  }
}
