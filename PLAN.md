# Balancing plan

Goal: balance the pole upright with a PD controller on the ESP32 (`sketches/cartpole/cartpole.ino`).

Conventions:
- Rotation is described as clockwise / counter-clockwise, viewed from the **front** of the rig.
- **Counter-clockwise = negative.**
- θ is the pole angle from upright, wrapped to −180°..+180°. ω is its angular velocity (rad/s).
- x is cart position from center, v is cart velocity, a is commanded cart acceleration.

## 1. Fix the rotation direction

- [ ] Tie the AS5600 DIR pin to GND (or 3V3). A floating DIR pin can make the direction unpredictable.
- [ ] From the front, rotate the pole slowly counter-clockwise and see whether raw goes up or down.
- [ ] Set `ANGLE_SIGN` so counter-clockwise reads negative (raw increases counter-clockwise → `-1`, otherwise `+1`).

## 2. Calibrate "down" at each home

- [ ] After homing, with the cart parked at center, wait for the pole to settle: every reading within ±2 counts of the first for 1 s.
- [ ] Average those readings to get `DOWN_RAW`.
- [ ] Recalibrate on every home instead of hardcoding it. A recent reading was 701 vs. the hardcoded `HOME_RAW = 686` (about 1.3° off).
- [ ] If it never settles, don't enter READY.

## 3. Choose the zero

Store "down", control from "up":

- `DOWN_RAW` is the calibration, since gravity defines it.
- For the controller: `θ = wrap(angle_from_down − 180°)`, in −180..+180.
- Near the top θ is small and continuous. The ±180 jump happens at the bottom, where we never balance.
- Angle-from-down stays available for swing-up later.

Wrap a raw difference into ±2048 counts:

```cpp
int d = raw - UP_RAW;
if (d > 2048)  d -= 4096;
if (d < -2048) d += 4096;
float theta = ANGLE_SIGN * d * (2 * PI / 4096.0);
```

## 4. Angular velocity (ω)

- [ ] Each control tick (5 ms / 200 Hz), take the wrapped change in raw, convert to radians, divide by dt.
- [ ] Low-pass filter it (one count of jitter ≈ 0.3 rad/s at 200 Hz): `omega = 0.7 * omega + 0.3 * newOmega`.
- [ ] Check: spinning the pole counter-clockwise reads negative ω.

## 5. Speed-ramped motion (no controller yet)

A stepper sets speed, not force. Bang-bang asks for infinite acceleration, which skips steps.

- [ ] Command an acceleration, integrate it into speed, and convert speed to a step interval:
  ```
  v = clamp(v + a * dt, -MAX_SPEED, MAX_SPEED)
  stepInterval = 1e6 / |v|   // µs, v in steps/s
  ```
- [ ] Two clocks in `loop()`: the control tick every 5 ms, the step tick as fast as possible. No `delay()`, minimal printing.
- [ ] Keep `direction` in sync with the sign of v so the existing limit-switch checks still work.
- [ ] Test: gentle back-and-forth, confirm `pos` returns to the same place it started (no skipped steps).
- [ ] Measure `STEPS_PER_METER` = `width` / rail travel in meters (GT2 20T at full step would be ~5000).

## 6. Controller

```
a = kAngle·θ + kOmega·ω + kPos·x + kVel·v      // m/s², all gains positive
```

- Same structure as `gym/pid.py` (cart and pole terms share a sign).
- Cart gains being positive is counter-intuitive but correct. With negated cart gains the linearized system is unstable.
- Starting values: kAngle 20–30 (must be > 9.8), kOmega 3–4, kPos 0, kVel 0.
- No I term unless the pole consistently leans one way (that means the upright reference is off).
- [ ] Check the direction by hand: tilt the pole slightly, and the cart should drive toward the side the top of the pole is leaning.

## 7. Safety modes

- [ ] `'b'` command → ARMED: motor enabled, cart still, waiting for the pole to be held within ~3° of upright.
- [ ] BALANCE: run the controller.
- [ ] Back to READY (`stop()`, v = 0) when |θ| > 30°, the cart is within ~200 steps of an end, or a limit switch triggers.
- Arming is manual, so the cart doesn't lunge when you pick up the pole. A sensible fall cutoff means EN doesn't flicker on and off (that caused noise before).

## 8. Tune

1. Pole gains only: raise kAngle until it fights back hard, then raise kOmega until it stops oscillating. Expect drift into the soft limit at this stage.
2. Add small kPos / kVel (start around 1 and 2) until it stays near center.
3. If `pos` drifts after a run, steps are being skipped: lower `MAX_ACCEL` or raise the A4988 current.

## Background (from the gym experiments)

- A bang-bang controller with the same force as a disturbance can only recover from short kicks. Peak tilt grows with the square of the kick length (4 steps → 5.6°, 5 → 9°, 6 → 19° vs. a 12° limit).
- Recovering from bigger disturbances needs more control authority (more cart acceleration), not different gains.
