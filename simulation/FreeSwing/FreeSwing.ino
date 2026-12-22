// Standalone diagnostic for the cartpole board. Keep the motor supply off.
#include <Wire.h>

void setup() {
  pinMode(21, OUTPUT);  // A4988 enable is active low
  digitalWrite(21, HIGH);
  Serial.begin(115200);
  Wire.begin(23, 22);
  Wire.setClock(100000);
  Wire.setTimeOut(10);
  Serial.println("time_us,rawAngle");
}

void loop() {
  static uint32_t last = 0;
  uint32_t now = micros();
  if (now - last < 5000) return;
  last = now;
  Wire.beginTransmission(0x36);
  Wire.write(0x0C);
  if (Wire.endTransmission(false) != 0 || Wire.requestFrom(0x36, 2) != 2) {
    Serial.println("sensor error");
    return;
  }
  int high = Wire.read();
  int low = Wire.read();
  Serial.printf("%lu,%d\n", (unsigned long)now, ((high << 8) | low) & 4095);
}
