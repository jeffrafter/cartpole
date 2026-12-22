# View Cartpole in MuJoCo on macOS

1. In Boundary, open **Cartpole NEMA.bdy**.
2. Choose **File → Export → MuJoCo (MJCF)**. Select the full assembly and uncheck **Dynamics only**.
3. Save as `simulation/cartpole.xml`. Keep the `meshes` folder beside it.
4. In Terminal, run

```sh
cd ~/Code/robots/cartpole
uv run --no-project --with mujoco python simulation/view.py simulation/cartpole.xml
```

The pole starts tilted and swings under gravity. **Space** pauses or resumes. Drag to orbit and scroll to zoom.

For the bundled demo, skip the export and omit `simulation/cartpole.xml` from the command.

## Watch it learn to balance (macOS)

1. Use the existing Cartpole_NEMA.xml export or pass your own visual export with --xml.
2. Start training in Terminal.

```sh
cd ~/Code/robots/cartpole
uv run --no-project --with mujoco mjpython simulation/train.py
```

3. Watch the best attempt after each round. Terminal shows the shortest balance across three starts. Replay the saved policy with

```sh
uv run --no-project --with mujoco mjpython simulation/train.py --replay
```

The policy learns four feedback gains for commanded cart acceleration. Each attempt begins near upright. The next exercise uses that learned balance policy.

## Learn swing-up (macOS)

From the project root, watch the trained swing-up.

```sh
uv run --no-project --with mujoco mjpython simulation/swingup.py --replay
```

To watch it learn again, run the same command without `--replay`. Each round shows the best attempt at double speed. The final replay runs at real speed. A completed run saves `simulation/swingup-policy.json`. The balance policy stays unchanged.

### What changed from balance training

1. **Reset** at zero radians (hanging). Measure the shortest angle to upright, including after a complete turn.
2. **Swing** with an initial push and timed cart motion. Search for the pump strength, centering, braking and initial acceleration.
3. **Catch** near the top when the pole is slow enough. Tune the angle gate and energy margin and switch to the four gains from `balance-policy.json`.
4. **Score** height and sustained balance. Reduce the score for cart travel and excessive force. Stop a trial if cart displacement exceeds 0.3054 m. A pass through the top alone earns no final hold.

The hold timer requires less than 0.15 rad of tilt and less than 1 rad/s of pole speed. For 250 randomized trials across 25 starts, replace `--replay` with `--check`. This exercise runs in simulation only.

### NEMA limits

Keep the matching `.xml.json` next to the XML. Both trainers combine the export with constants from `sketches/cartpole/cartpole.ino` and the homing reading in `simulation/calibration.json`. After changing limits, retrain balance first, then swing-up.

- 52,864 pulses × 0.0125 mm gives 660.8 mm switch to switch. Each side has 330.4 mm minus 25 mm of clearance. Enter switch travel in CAD only if the joint represents switch travel. The trainer takes the smaller of the CAD and calibrated bounds.
- The sketch caps speed at 0.64 m/s and acceleration at 5 m/s². Acceleration can change by 2 m/s² every 5 ms (400 m/s³).
- The trainer requests acceleration, overriding the exported velocity mode. MuJoCo tracks the scaled acceleration up to a speed-dependent force cap bounded by the exported 10 N.
- The sketch only balances within ±20° of upright. Swing-up is simulation-only. Saved gains use metres, radians and seconds, unlike the sketch.

### Randomized training and validation

From the project root, run the first two commands after changing the uncertainty settings. Run just the last command to test the saved policy.

```sh
uv run --no-project --with mujoco python simulation/train.py --headless
uv run --no-project --with mujoco python simulation/swingup.py --headless
uv run --no-project --with mujoco python simulation/swingup.py --check
```

Each 20 s validation run must finish with at least 5 s upright. Use `--trials 500 --seed 40000` for another sample. The check exits nonzero on any failure. Training and replay use fixed seeds for reproducibility.

- Boundary supplies the effort and latency ranges. Each trial draws a fixed observation delay and effort scale. The latter scales the acceleration command and available force. Motoring force falls linearly with speed. Braking keeps the scaled static cap.
- The simulated AS5600 adds Gaussian noise before rounding to 4096 counts. The filter uses firmware alpha and beta with wrap correction. Swing-up also estimates speed over five ticks. The simulated cart readout rounds to pulses and occasionally accumulates one pulse of position error.
- `uncertainty.json` contains estimates for encoder noise, missed pulses, added viscous friction, mass variation, inertia variation beyond mass scaling, and force loss. Replace these estimates with bench measurements when available. This approximates tracking and count drift without simulating individual coil currents or a physical stall.

### Push the pole

```sh
uv run --no-project --with mujoco mjpython simulation/swingup.py --interactive
```

Focus the viewer. After balance, press **J / L** for a small push or **U / O** for a strong push in either direction. Close the window to finish. These are 100 ms torques at the hinge, ±0.075 or ±0.55 N·m. They approximate a push on the pole. The cart still stops the trial at a motion limit.

For an automated demo use `--replay --pushes`. For 250 randomized 35 s tests use `--check --pushes --seed 70000`. Each test waits for centered balance before each push, varies torque by ±15%, and reverses direction between pushes. Passing requires both pushes, at least 5 s of final balance, and the last 2 s within 20 mm of center. The recovery count tracks trials leaving the estimated ±20° window after the second push.

The simulated controller retries swing-up from the current state, reducing energy after fast passes through upright. The physical ESP32 still stops after a fall.

### Export the trained controller to Arduino

From the project root, run this after training both policies.

```sh
uv run --no-project --with mujoco python simulation/export_policy.py --check
```

The exporter reads the balance gains embedded in `swingup-policy.json`, checks the saved limits against the current calibration, sketch and Boundary export, and calculates gravity scale from the XML. It cannot establish whether the XML inertias changed since training. Retrain after model edits.

With `--check`, a host C++ compiler builds the library and replays Python observations. The comparison covers acceleration requests and nominal limiting, excluding random plant effects. Omit the flag to export without a host compiler.

In Arduino IDE, choose **Sketch → Include Library → Add .ZIP Library…** and select `simulation/export/CartpolePolicy.zip`. Open **File → Examples → CartpolePolicy → Shadow**. This standalone example has no motor commands. Re-exporting updates the local ZIP and source folder. Refresh the installed copy separately after retraining.

See the [library API](cpp/README.md) and [firmware integration plan](FIRMWARE-INTEGRATION.md) before connecting the controller to hardware.

### Near-end disturbance tests

Run from the repository root. The existing balance and swing gains stay fixed. Training searches the braking reserve (metres) and speed lookahead (seconds), in that order in the saved `rail` array. The candidate stays separate from the original policy and export.

```sh
uv run --no-project --with mujoco python simulation/rail.py --train
uv run --no-project --with mujoco python simulation/swingup.py --policy simulation/rail-policy.json --check --pushes --seed 70000
uv run --no-project --with mujoco python simulation/export_policy.py --policy simulation/rail-policy.json --out simulation/rail-export --check
```

Omit `--train` to compare saved policies. Both face identical 25 s scenarios starting near upright, 200–280 mm off center, moving outward at up to 0.30 m/s. Three 100 ms pushes begin at 0, 0.45 and 1.1 s. Added command delay ranges from 0 to 20 ms. These are stress assumptions. The simulated run terminates on crossing the software boundary. No contact with a physical switch is modeled. A successful run receives all three pushes, ends balanced for 5 s and stays within 20 mm of center for the last 2 s.

### Measure pole friction

1. Disconnect motor power. Fix the carriage mechanically at center so it cannot translate. Leave the pole free to rotate. Power the ESP32 and encoder by USB.
2. Upload [FreeSwing](FreeSwing/FreeSwing.ino) in Arduino IDE. This temporarily replaces the running controller on the ESP32. Close Serial Monitor.
3. Run the capture command below from the project root. At the recording prompt, raise the pole to approximately horizontal and release without pushing. Let it swing undisturbed. If needed, specify `--port /dev/cu.usb…` and `--seconds 90`.
4. Run the second command to get `swing.fit.json` and `swing.svg`. Repeat from the other side with a new filename. Restore the original cartpole sketch before normal operation.

```sh
uv run --no-project --with pyserial python simulation/free_swing.py swing.csv --capture
uv run --no-project --with mujoco python simulation/free_swing.py swing.csv
```

The logger uses device timestamps and 12-bit AS5600 counts. For existing logs the required CSV columns are `time_us,rawAngle`. Avoid moving the cart or touching the pole during decay. The analysis uses the fixed-cart pivot inertia from the current NEMA XML, derives the gravity term from amplitude-corrected periods, and fits nonnegative viscous and dry friction from energy lost between turning points. The shaded region compares predicted and recorded amplitudes on the last 30% of peaks. Absolute torque estimates scale with the assumed inertia. Air drag and bearing losses are combined. The tool does not change CAD, training or motor parameters.

### Replay with measured pivot losses

Keep `swing.csv` and `swing175.csv` in the project root. The following commands share a fit of viscous, dry and quadratic losses from both recordings. The measured values replace the simulated pivot damping draw. The original policy, motor model and CAD inertia stay fixed.

```sh
uv run --no-project --with mujoco mjpython simulation/swingup.py --replay --calibrated
uv run --no-project --with mujoco python simulation/compare_pivot.py
```

Omit `--calibrated` to see the baseline. The comparison writes `simulation/pivot-comparison.csv` with paired 30 s runs. Peak angle is measured from hanging, with upright at 180°. A pass requires at least 5 s upright and the last 2 s within 20 mm of center.

### Compare saved simulations

Extract [original.zip](original.zip) to an empty directory to preserve the pre-retraining state. The [calibrated version](calibrated/README.md) is also archived in [calibrated.zip](calibrated.zip). From the project root, replay the original, the original with measured losses, then the retrained controller with measured losses and earlier braking.

```sh
uv run --no-project --with mujoco mjpython simulation/swingup.py --replay
uv run --no-project --with mujoco mjpython simulation/swingup.py --replay --calibrated
uv run --no-project --with mujoco mjpython simulation/calibrated/swingup.py --replay --policy simulation/calibrated/rail-policy.json
```

### RailMap vertical calibration

Use [RailMap](RailMap/RailMap.ino) on the same ESP32 wiring as the cartpole sketch. This standalone diagnostic moves the cart. The pole must hang freely, the carriage must be free to travel and both switches must work. Begin between the switches. Keep clear and keep the motor power cutoff accessible. Upload with motor power off. Close Serial Monitor and restore motor power before typing START.

From the repository root run

```sh
uv run --no-project --with numpy --with pyserial python simulation/rail_map.py RailMap.csv --capture
```

Use `--port /dev/cu.…` if multiple boards are connected. Typing START begins homing to the right then left. Ctrl-C requests a stop. The sketch also stops on heartbeat loss, timeout or unexpected switch activation. Reset the board before repeating with a new CSV name.

The scan assumes 1/16 microsteps and 80 pulses/mm. It expects a homed width of 52,000–54,000 pulses. It visits −300 through +300 mm in 75 mm increments, then reverses. At +300 mm both readings are taken in place. Each window allows 2 s for settling and records 6 s of angle samples. The cart returns to center and releases the driver. Allow about four minutes.

The analyzer fits out residual small swings and infers upright as hanging plus 2048 counts modulo 4096. It writes RailMap.points.csv and, if the repeat and quality checks pass, RailMap.h. The two-count repeat tolerance is a screening threshold. Compare center against an independent upright measurement to detect magnet or encoder bias. This estimates a position-dependent angle reference. It cannot independently measure cross-slope or downhill cart force.

To analyze the saved CSV again, omit `--capture`. Keep the CSV for comparison. No control sketch is edited.

#### Use the generated table

Copy RailMap.h beside cartpole.ino and include it with `#include "RailMap.h"`. For the current ANGLE_SIGN of −1 replace the two lines that compute theta and subtract trackTiltDeg with

```cpp
float theta = RailMap::errorDeg(x, rawAngle);
```

Keep the existing filter and conversion to policy radians. Use centered pulse position x after homing. The helper clamps past the outer points. Remove the old trackTiltDeg function and the three UPRIGHT constants. For the degrees diagnostic still used by readAngle, replace FAKE_DOWN_RAW with `(RailMap::uprightRaw(0) - 2048.0f)` and wrap the resulting degrees to [0, 360). For the theta diagnostic use the same helper with the actual centered position when homed. Check that the reported error is near zero upright and increases for a right lean before enabling control.
