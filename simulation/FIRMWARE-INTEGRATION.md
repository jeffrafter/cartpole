# Cartpole NEMA firmware integration plan

Keep the existing ESP32 loop, homing, AS5600 and FastAccelStepper. Add a small controller that reads four state values and requests cart acceleration. Training stays on the Mac. The ESP32 needs neither MuJoCo nor a neural network runtime.

**First milestone** — Run the new balance controller in shadow mode. Log what it would command while the existing controller retains exclusive control of the motor. Keep the existing `b` command available as the baseline throughout the rollout.

## 1. Freeze a reproducible reference

- Use [swingup-policy.json](swingup-policy.json) as one paired set of swing and balance gains. Retraining balance alone can leave the embedded balance gains behind.
- Generate a versioned C++ header on the Mac with named gains, units, the model’s gravity scale from `gravity_scale()`, and expected calibration. Record the policy and model hashes in the build. Check the pulse conversion, control period and limits against the sketch before arming.
- Port the decision logic in [swingup.py](swingup.py) and the command limits in [hardware.py](hardware.py) into a standalone, host-testable C++ function. Keep sensor reads, timing, serial output and stepper calls in [the sketch](../sketches/cartpole/cartpole.ino).
- Keep random noise, simulated pushes, force calculations, randomized effort and simulator ground truth off the ESP32. They model the environment. The hardware already supplies the real observations and motor response.

## 2. Establish one coordinate system

| Signal | Conversion for the controller |
|---|---|
| Cart position x | Centered step count × 0.0000125 m per pulse |
| Cart speed v | Signed speed in mHz ÷ 1000 × 0.0000125 m per pulse |
| Pole angle θ | Radians, zero hanging, π upright. Keep a continuous estimate across turns. |
| Pole speed ω | Filtered radians per second, with the same positive direction as θ |
| Output | Signed m/s² × 80,000 pulses/m, rounded after limiting for `moveByAcceleration` |

**Resolve signs before motor control.** The sketch computes `setpoint − measurement` in degrees. Python uses wrapped `θ − π` in radians. The AS5600 already has `ANGLE_SIGN = -1`. Record both lean directions, both cart directions and a full rotation with motor output disabled. Compare with the same poses in MuJoCo. Map the axes once at the boundary and apply the measured track tilt once. Verify that an upright lean requests cart motion toward the lean. Never paste the four Python gains directly into the current degree-based equation.

Use one fresh sample per nominal 5 ms tick. Initialize the angle from the first valid sample and angular velocity to zero. Wrap the alpha-beta prediction residual to ±π, using α = 0.2 and β = 0.02. Preserve continuous angle history for the five-tick swing speed estimate. Use timestamps to detect stale samples and measure jitter. Test wrap crossings in both directions before enabling swing-up.

## 3. Keep one motor command path

The timer and loop in the sketch currently check `mode == MODE_CONTROL`. Keep that outer mode and add internal controller phases so the limit switches and angle watchdog remain active throughout. Preserve homing, operator stop, hard limits, stale-angle checks and fault latching. Review every stop path before adding a new command.

1. Read a fresh state and check health. Reject invalid readings, lost homing and inconsistent calibration.
2. Calculate the requested acceleration from the selected controller. For balance use `kx*x + kv*v + kθ*wrap(θ − π) + kω*ω`. The x and v terms bring the cart home while it balances. Avoid a simultaneous position move.
3. Apply predictive rail braking and the speed-aware acceleration ramp from the simulation. Retain the independent soft-limit stop. Carry the previous command across phase changes so handoffs respect slew limits.
4. Issue one bounded command. Log requested and applied acceleration separately. Confirm on the bench how FastAccelStepper handles reversals, near-zero commands and the configured speed cap.

At the measured 52,864 pulses the soft bound is ±24,432 pulses (±305.4 mm). Recompute from each valid home using half the measured width minus 2,000 pulses and respect any tighter configured bound. The nominal caps are 51,200 pulses/s, 400,000 pulses/s² and a change of 160,000 pulses/s² per 5 ms. Verify stopping distance with the real load and timing before relying on the simulated braking margin. Step count cannot detect a slipping belt or missed steps.

## 4. Enable one behavior at a time

| Stage | Behavior | Advance when |
|---|---|---|
| Host replay | Feed identical timestamped traces to Python and C++. Include ±π crossings, saturation, rail approaches, sensor stalls, catch and fall. | Phase decisions agree and rounded commands agree within one pulse/s² away from threshold ties. Fault tests always stop. |
| Shadow | Run both controllers, with only the original writing to the driver. Log timestamp, raw angle, x, v, θ, ω, phase, requested/applied command and stop reason using buffered telemetry. | Signs, units, timing and saturation are understood. Replay real traces on the host. |
| Balance only | Explicit opt-in near upright after homing. Keep the existing ±20° fall stop. Test centering from offsets on both sides. | Repeated 30 s holds, final 2 s within ±20 mm, no limit or timing faults. |
| Disturbance | Validate small repeatable perturbations in both directions with a clear operating area and independent stop available. | The pole stays upright and returns to center. Compare peak travel and settling time with simulation. |
| Swing-up | Separately arm from hanging. Port kick, energy pump, five-tick velocity blend, overshoot trim and catch gate. A failed catch ends this first hardware test. | Consistent catches from both sides with measured braking room. |
| Recovery | Separately opt in to bounded retries after a balance loss. | Recover from controlled disturbances and verify that timeout, operator stop and every fault prevent another attempt. |

### Recovery contract

Keep balance-only operation as the default. In explicitly armed recovery mode, a fall outside ±20° can request swing-up again only with fresh sensors, valid home and enough stopping room. Continue from the measured motion and preserve filter history. Clear the hold timer. Use the rest kick only after confirming the pole is hanging and nearly stationary. Reduce energy after fast passes through upright. Use the same angle and approach-speed gate as Python to catch again.

Start testing with **one retry and a 15 s timeout** as proposed limits. Validate these in simulation before hardware use. A limit trip, stale sensor, uncertain position, stop request or expired attempt goes to a latched stop. Require explicit rearming and re-home if position is uncertain. Never turn a fault into a recovery attempt.

## 5. Close the simulation gap

The controller in simulation assumes acceleration tracking up to a modeled force cap. Measure real acceleration, reversal delay, timing jitter, coast-down friction and position drift against an independent reference. Update [uncertainty.json](uncertainty.json) and the Boundary drive settings from measurements. Repeat training and the [randomized push checks](QUICKSTART.md) before promoting a new policy. Keep the previous build and policy together for rollback.
