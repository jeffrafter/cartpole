#include <Wire.h>

#define AS5600_ADDR 0x36
#define RAW_ANGLE_HIGH_BYTE 0x0C

const int LED_PIN = 2;
const int DIR_PIN = 18;
const int STEP_PIN = 19;
const int ENABLE_PIN = 21;
const int LIMIT_PIN_1 = 27; // Right
const int LIMIT_PIN_2 = 13; // Left
const int LIMIT_DEBOUNCE = 5;

const int AS5600_SDA_PIN = 23;
const int AS5600_SCL_PIN = 22;

const int ANGLE_EVERY = 1000;

const int STEPS_PER_REV = 200;
const int TWO_TURNS = STEPS_PER_REV * 2;
const int STEP_DURATION = 5; // Minimum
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

void setup() {
  digitalWrite(ENABLE_PIN, HIGH); // Motor disabled

  pinMode(LIMIT_PIN_1, INPUT_PULLUP);
  pinMode(LIMIT_PIN_2, INPUT_PULLUP);
  pinMode(LED_PIN, OUTPUT);
  pinMode(DIR_PIN, OUTPUT);
  pinMode(STEP_PIN, OUTPUT);
  pinMode(ENABLE_PIN, OUTPUT);

  Serial.begin(115200);

  Wire.begin(AS5600_SDA_PIN, AS5600_SCL_PIN);

  // Wait 2 seconds
  delay(2000);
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

uint16_t readAngleRaw() {
  Wire.beginTransmission(AS5600_ADDR);
  Wire.write(RAW_ANGLE_HIGH_BYTE); // RAW ANGLE high byte
  Wire.endTransmission(false);

  Wire.requestFrom(AS5600_ADDR, 2);

  if (Wire.available() < 2) {
    return 0;
  }

  uint16_t high = Wire.read();
  uint16_t low  = Wire.read();

  return ((high << 8) | low) & 0x0FFF;
}

void stop() {
  Serial.println("Stop");
  digitalWrite(ENABLE_PIN, HIGH); // Motor released
  direction = -1;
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
  digitalWrite(ENABLE_PIN, LOW); // Motor enabled
  last = micros();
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

  if (readCommand()) {
    return;
  }

  // Moving right, hit the right stop
  if (direction == DIR_RIGHT && digitalRead(LIMIT_PIN_1) == LOW) {
    limitPin1Count++;
    if (limitPin1Count >= LIMIT_DEBOUNCE) {
      Serial.println("Limit 1 hit");

      if (mode == MODE_HOMING_RIGHT) {
        width = 0;
        direction = DIR_LEFT;
        mode = MODE_HOMING_LEFT;
      } else {
        stop();
      }

      return;
    }
  } else {
    limitPin1Count = 0;
  }

  // Moving left, hit the left stop
  if (direction == DIR_LEFT && digitalRead(LIMIT_PIN_2) == LOW) {
    limitPin2Count++;
    if (limitPin2Count >= LIMIT_DEBOUNCE) {
      Serial.println("Limit 2 hit");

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
  } else {
    limitPin2Count = 0;
  }

  // Show the angle if not at the home
  if (loops % ANGLE_EVERY == 0) {
    uint16_t raw = readAngleRaw();

    if (raw != HOME_RAW) {
      float degrees = raw * 360.0 / 4096.0;

      Serial.print("Raw: ");
      Serial.print(raw);

      Serial.print("   Angle: ");
      Serial.print(degrees, 2);

      Serial.println(" deg");
    }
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
        mode = MODE_READY;
      }
    }
  }
}

