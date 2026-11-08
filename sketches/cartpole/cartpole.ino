#include <Wire.h>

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
const int ANGLE_EVERY_MS = 8;

// Stepper
const int DIR_PIN = 18;
const int STEP_PIN = 19;
const int ENABLE_PIN = 21;
const int STEP_DURATION = 5;  // Minimum
const int STEP_DELAY = 1000;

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

const int DIR_RIGHT = LOW;
const int DIR_LEFT = HIGH;

int mode = 0;
int direction = -1;
int speed = 0;
int pos = -1;
int lastPos = -1;
int dest = -1;
int width = -1;

int limitPin1Count = 0;
int limitPin2Count = 0;

unsigned long last = 0;
unsigned long loops = 0;

uint16_t rawAngle = 0;
float degrees = 0;
unsigned long lastAngleMs = 0;

int down_raw = -1;

void setup() {
  digitalWrite(ENABLE_PIN, HIGH);  // Motor disabled

  pinMode(LIMIT_PIN_1, INPUT_PULLUP);
  pinMode(LIMIT_PIN_2, INPUT_PULLUP);
  pinMode(LED_PIN, OUTPUT);
  pinMode(DIR_PIN, OUTPUT);
  pinMode(STEP_PIN, OUTPUT);
  pinMode(ENABLE_PIN, OUTPUT);

  Serial.begin(115200);

  Wire.begin(AS5600_SDA_PIN, AS5600_SCL_PIN, 400000);

  // Wait 2 seconds
  delay(2000);
}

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
      stop();
      reset();

      return RESET_COMMAND;
    }

    if (value == HOME_COMMAND) {
      Serial.println("Homing");
      stop();
      reset();
      start();

      direction = DIR_RIGHT;
      mode = MODE_HOMING_RIGHT;

      return HOME_COMMAND;
    }
  }

  return 0;
}

unsigned long worstAngleDt = 0;
unsigned long angleErrCount1 = 0;
unsigned long angleErrCount2 = 0;
unsigned long angleErrCount3 = 0;
unsigned long angleErrCount4 = 0;
unsigned long angleErrCount5 = 0;

bool readAngle() {
  // Only read the angle every N milliseconds because it is a slow operation
  if ((millis() - lastAngleMs) < ANGLE_EVERY_MS) return false;
  lastAngleMs = millis();

  Wire.beginTransmission(AS5600_ADDR);
  Wire.write(RAW_ANGLE_HIGH_BYTE);  // RAW ANGLE high byte

  unsigned long t0 = micros();
  uint8_t err = Wire.endTransmission(false);   // 0 = OK, 2/3 = NACK, 5 = timeout
  uint8_t n = Wire.requestFrom(AS5600_ADDR, 2);
  unsigned long dt = micros() - t0;

  if (dt > worstAngleDt) worstAngleDt = dt;
  if (err == 1) angleErrCount1++;
  if (err == 2) angleErrCount2++;
  if (err == 3) angleErrCount3++;
  if (err == 4) angleErrCount4++;
  if (err == 5) angleErrCount5++;

  if (Wire.available() < 2) {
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

void stop() {
  Serial.println("Stop");
  digitalWrite(ENABLE_PIN, HIGH);  // Motor released
  speed = 0;
}

void reset() {
  Serial.println("Reset");
  mode = MODE_RESET;
  direction = -1;
  speed = 0;
  dest = -1;
  pos = -1;
  width = -1;
}

void start() {
  Serial.println("Start");
  digitalWrite(ENABLE_PIN, LOW);  // Motor enabled
  last = micros();
  speed = 1;
}

void move() {
  if (direction == -1) return;

  digitalWrite(DIR_PIN, direction);
  digitalWrite(STEP_PIN, HIGH);
  delayMicroseconds(STEP_DURATION);
  digitalWrite(STEP_PIN, LOW);

  if (direction == DIR_LEFT) {
    pos -= 1;
  } else if (direction == DIR_RIGHT) {
    pos += 1;
  }

  // if (lastPos != pos) {
  //   Serial.println(String("Moved: ") + pos);
  // }
  lastPos = pos;
}

void loop() {
  loops++;

  const int limit = checkLimits();

  if (readCommand()) {
    return;
  }

  readAngle();

  // Moving right, hit the right stop
  if (direction == DIR_RIGHT && limit == 1) {
    if (mode == MODE_HOMING_RIGHT) {
      width = 0;
      direction = DIR_LEFT;
      mode = MODE_HOMING_LEFT;
    } else {
      stop();
    }

    return;
  }

  // Moving left, hit the left stop
  if (direction == DIR_LEFT && limit == 2) {
    if (mode == MODE_HOMING_LEFT) {
      Serial.println(String("Width: ") + width);

      direction = DIR_RIGHT;
      mode = MODE_HOMING;
      pos = 0;
      dest = width / 2;
    } else {
      stop();
    }
    return;
  }

  // Handle moves
  const bool moving = mode == MODE_HOMING_RIGHT || mode == MODE_HOMING_LEFT || mode == MODE_HOMING;
  const unsigned long now = micros();
  if (moving && (now - last >= STEP_DELAY)) {
    // last += STEP_DELAY;
    last = now;
    move();

    if (mode == MODE_HOMING_LEFT) {
      width++;
    }

    if (pos > 0 && pos == dest) {
      stop();

      if (mode == MODE_HOMING) {
        Serial.println("Home");
        Serial.println(String("Worst dt: ") + worstAngleDt);
        Serial.println(String("err 1: ") + angleErrCount1);
        Serial.println(String("err 2: ") + angleErrCount2);
        Serial.println(String("err 3: ") + angleErrCount3);
        Serial.println(String("err 4: ") + angleErrCount4);
        Serial.println(String("err 5: ") + angleErrCount5);
        mode = MODE_READY;
        // Home is pos 0
        pos = 0;
      }
    }
  }
}
