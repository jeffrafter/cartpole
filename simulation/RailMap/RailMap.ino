// Standalone cartpole rail calibration. Commands are sent by rail_map.py.
// No movement at boot. Reset the board to clear a fault.
#include <FastAccelStepper.h>
#include <Wire.h>

constexpr int RIGHT_PIN=27, LEFT_PIN=13, ENABLE_PIN=21;
constexpr long MARGIN=2000, EXTENT=24000, SPACING=6000;
FastAccelStepperEngine engine;
FastAccelStepper *motor=nullptr;
enum Phase { IDLE, RIGHT_HOME, LEFT_HOME, TRAVEL, SAMPLE, CENTERING, FINISHED, FAULT };
Phase phase=IDLE;
unsigned long heartbeat=0, started=0, lastSample=0;
long halfWidth=0, target=0;
int visit=0;
bool leavingRight=false, leavingLeft=false;

// Match the controller's three consecutive 1 ms switch samples.
struct SwitchInput {
  unsigned long last=0;
  uint8_t hits=0;
  bool active(bool low, unsigned long now) {
    if (!low) hits=0;
    else if (now-last>=1) {
      last=now;
      if (hits<3) ++hits;
    }
    return hits>=3;
  }
};
SwitchInput rightInput, leftInput;

void fail(const char* reason) {
  long pos=motor ? motor->getCurrentPosition() : 0;
  if (motor) {
    motor->forceStop();
    motor->disableOutputs();
  }
  digitalWrite(ENABLE_PIN,HIGH);
  phase=FAULT;
  Serial.printf("ERROR,%s,position=%ld,elapsed_ms=%lu,right_active=%d,left_active=%d\n",
                reason,pos,millis()-started,rightInput.hits>=3,leftInput.hits>=3);
}

int readRaw() {
  Wire.beginTransmission(0x36);
  Wire.write(0x0C);
  if (Wire.endTransmission(false) || Wire.requestFrom(0x36,2)!=2) return -1;
  int hi=Wire.read();
  int lo=Wire.read();
  return ((hi<<8)|lo)&4095;
}

void nextMove() {
  // Positions are measured from the left switch until the scan ends.
  long x=visit<9 ? -EXTENT+visit*SPACING : EXTENT-(visit-9)*SPACING;
  if (visit==18) x=0;
  target=halfWidth+x;
  if (labs(x)>halfWidth-MARGIN) return fail("insufficient travel");
  phase=visit==18 ? CENTERING : TRAVEL;
  started=millis();
  // At the right endpoint take a second independent time window in place.
  if (motor->getCurrentPosition()==target) return;
  if (motor->moveTo(target)!=MOVE_OK) fail("move rejected");
}

void setup() {
  pinMode(ENABLE_PIN,OUTPUT);
  digitalWrite(ENABLE_PIN,HIGH);
  Serial.begin(115200);
  pinMode(RIGHT_PIN,INPUT_PULLUP);
  pinMode(LEFT_PIN,INPUT_PULLUP);
  for (int pin : {17,16,4}) {
    pinMode(pin,OUTPUT);
    digitalWrite(pin,HIGH);
  }
  Wire.begin(23,22);
  Wire.setClock(100000);
  Wire.setTimeOut(10);
  engine.init();
  motor=engine.stepperConnectToPin(19);
  if (!motor) return fail("stepper unavailable");
  motor->setDirectionPin(18,false);
  motor->setEnablePin(ENABLE_PIN);
  motor->setAutoEnable(false);
  motor->disableOutputs();
  motor->setSpeedInHz(4000); // 50 mm/s at 80 pulses/mm
  motor->setAcceleration(8000);
}

void loop() {
  if (phase==FAULT || phase==FINISHED) return;
  bool rawRight=digitalRead(RIGHT_PIN)==LOW, rawLeft=digitalRead(LEFT_PIN)==LOW;
  unsigned long sampleTime=millis();
  bool right=rightInput.active(rawRight,sampleTime);
  bool left=leftInput.active(rawLeft,sampleTime);
  while (Serial.available()) {
    int cmd=Serial.read();
    if (cmd=='!') return fail("operator stop");
    if (cmd=='?') Serial.println("RAILMAP1");
    if (cmd=='.') heartbeat=millis();
    if (cmd=='G' && phase==IDLE) {
      if (rawLeft || rawRight || readRaw()<0) return fail("check switches and encoder");
      started=heartbeat=millis();
      phase=RIGHT_HOME;
      motor->enableOutputs();
      if (motor->runForward()!=MOVE_OK) return fail("homing rejected");
      Serial.println("HOMING");
    }
  }
  if (phase==IDLE) return;
  unsigned long now=millis();
  long pos=motor->getCurrentPosition();
  if (now-heartbeat>750) return fail("host disconnected");
  if (now-started>20000) return fail("timeout");
  if (left && right) return fail("both switches");
  if (phase==RIGHT_HOME) {
    if (left) return fail("left switch active while homing right (GPIO 13)");
    if (labs(pos)>54000) return fail("right switch not detected within 54000 pulses (GPIO 27)");
    if (right) {
      motor->forceStopAndNewPosition(0);
      Serial.printf("RIGHT,%ld\n",pos);
      leavingRight=true;
      phase=LEFT_HOME;
      started=now;
      if (motor->runBackward()!=MOVE_OK) return fail("reverse rejected");
    }
    return;
  }
  if (phase==LEFT_HOME) {
    if (!right && pos < -160) leavingRight=false;
    if (right && (!leavingRight || pos < -800)) return fail("right switch active while homing left (GPIO 27)");
    if (pos < -54000) return fail("left switch not detected within 54000 pulses (GPIO 13)");
    if (left) {
      motor->forceStopAndNewPosition(0);
      halfWidth=(-pos)/2;
      if (halfWidth<EXTENT+MARGIN || halfWidth>27000) return fail("unexpected width");
      Serial.printf("WIDTH,%ld\n",-pos);
      leavingLeft=true;
      nextMove();
    }
    return;
  }
  if (!left && pos>160) leavingLeft=false;
  if (right || (left && (!leavingLeft || pos>800))) return fail("unexpected switch");
  if (visit>0 && labs(pos-halfWidth)>halfWidth-MARGIN) return fail("travel limit");
  if (phase==TRAVEL || phase==CENTERING) {
    if (motor->isRunning()) return;
    if (pos!=target) return fail("position mismatch");
    if (phase==CENTERING) {
      motor->disableOutputs();
      phase=FINISHED;
      Serial.println("DONE");
      return;
    }
    phase=SAMPLE;
    started=now;
    Serial.printf("POINT,%d,%ld\n",visit,pos-halfWidth);
  }
  if (now-started<2000) return;
  if (now-started>=8000) {
    ++visit;
    nextMove();
    return;
  }
  if (now-lastSample>=10) {
    lastSample=now;
    int raw=readRaw();
    if (raw<0) return fail("encoder read");
    Serial.printf("DATA,%d,%ld,%lu,%d\n",visit,pos-halfWidth,now-started,raw);
  }
}
