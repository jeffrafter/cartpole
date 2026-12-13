# Controller profiles in Boundary

Open the updated Boundary client, select the **moving link** in assembly mode, and expand **Robot Export → Simulation & metadata → Controller & training**. Use Cart Base for the cartpole. Pick a profile, edit its settings, click **Apply simulation settings**, and save the assembly. Switching profiles resets that draft's tuning. Choose **Raw motor** to remove the profile.

The saved Cartpole NEMA example uses A4988 velocity commands at 200 Hz. For a rotary load, choose RobStride for an integrated actuator or moteus C1 for a separately driven brushless motor. Select the motor housing under **Motor driving this joint**. Keep the housing attached to the parent. A simulation profile describes host control behavior. It does not configure hardware, transmit CAN messages, read controller firmware or train a policy. The firmware tag records the version you used. The two rotary presets start with the same illustrative gains for comparison. Tune against the actual load before interpreting either as a hardware prediction.

## Export and run

Export MJCF, keep its adjacent XML.json, and copy the exported XML.motors.py to boundary_motor.py in your training directory. The included examples already have this layout. The JSON records the selected action order, observations, limits, performance targets and randomization ranges. URDF has the same companion settings, with control behavior left to the consuming application. The Python helper runs the loop for MuJoCo. An XML-only load still accepts raw actuator effort.

From this directory, with MuJoCo installed, try the following example.

```python
import mujoco
from boundary_motor import Motors

path = "electrical.xml"
model = mujoco.MjModel.from_xml_path(path)
data = mujoco.MjData(model)
motors = Motors(model, data, path)
motors.reset(seed=42)
for _ in range(1000):
    state = motors.policy_step({"Cart_travel": 0.025})  # m/s
print(state["Cart_travel"], state["Pole_pivot"])
```

Each policy_step call advances one physics tick. Submit a new command or use an empty dictionary to hold the previous one. The controller samples at the configured rate, quantized to physics ticks. Its watchdog sets effort to zero after a command timeout. Supply raw inputs on every tick for unprofiled actuators. For each new episode, reset MuJoCo data first, then call motors.reset() for nominal values or motors.reset(seed=integer) for a reproducible random draw. Use one Motors instance per environment. The original motors.step() still accepts raw effort or cumulative electrical stepper pulses and bypasses the host controller.

## Actions and observations

| Mode | Ordered policy inputs | Interpretation |
|---|---|---|
| effort | effort | Joint force or torque plus configured feedforward |
| velocity | velocity | PI velocity tracking using Kp and Ki, or a stepper pulse trajectory |
| position | position | Position PID with velocity feedback, or a stepper pulse trajectory |
| impedance | position, velocity, feedforward | Fixed stiffness and damping |
| adaptive | position, velocity, feedforward, kp, kd | Per-command stiffness and damping clipped to the saved ceilings |

Use scalars for one input or a list or dictionary matching the action fields. Use metres, radians, seconds, newtons and newton-metres. Position Kp is effort per position unit. Kd is effort per velocity unit. Velocity Kp is effort per velocity unit. The helper treats Kp and Kd as absolute SI gains. Convert to the actual controller's units and command conventions before any separate hardware implementation.

The electrical stepper accepts position or velocity targets. Its microstep count and belt conversion determine the winding phase. The helper distributes pulse targets across each controller interval. The electrical stepper bypasses the host PID gains. It does not reproduce individual switching events.

State includes selected fields for each controlled joint plus position and velocity for passive joints. Position and velocity are simulated ground truth. Encoder filtering applies inside the controller. Effort is the applied control command. The optional temperature observation defaults to 25 °C. Supply temperatures explicitly, for example `motors.policy_step(actions, temperatures={"fixture_to_load": 55})`. There is no heat-generation model.

## Limits, tuning and uncertainty

- Keep joint viscous damping for physical drag. Controller Kd is active feedback. The position loop applies velocity feedback without differentiating a discontinuous position command.
- The actuator effort cap bounds the final output. The hold cap applies at rest, with zero inheriting the actuator cap. Effort scale and temperature derating reduce available effort. A temperature cutoff of zero disables the thermal model.
- Speed, acceleration and optional jerk shape setpoints. The backlash setting approximates lost motion using a position-error gap. Mechanical compliance, backlash impacts and controller firmware internals are outside this approximation.
- The inspector preview is a single-load position-loop estimate using the specified test mass or inertia. It does not model the whole assembly. The time-domain test below runs the exported assembly with other profiled actuators initially idle and uses a separate MuJoCo data instance.
- Enable per-field ranges for independent uniform draws. The cart example varies gains, latency and available effort. For the electrical stepper, gain variation does not affect the pulse trajectory. Adaptive action gains override the sampled nominal gains within the configured ceilings.

## Reproduce the measurements

The [interactive chart](controllers/robstride-02.sweep.html) shows nominal and randomized trajectories for a 0.1 rad step on a **synthetic 0.02 kg·m² load**. The [CSV](controllers/robstride-02.sweep.csv) includes all 256 seeds. These are simulated responses. The RobStride fixtures use catalog output limits and transmission mode. The moteus C1 example uses a hypothetical 2 N·m actuator. The low-effort nominal test does not reach the motor limits, so identical nominal results are expected on these identical loads.

The rise time spans 10% to 90%. Settling uses a 2% band and requires at least 50 ms of remaining samples. Final error is measured at two seconds. Damping ratio is estimated from overshoot under a second-order approximation and is left unresolved for responses without an appropriate peak. The 5% overshoot result tests that metric alone.

```sh
uv run --with mujoco check_controllers.py
uv run --with mujoco controller_sweep.py --count 256 --seed 0
```

Use --xml and --joint for another position, impedance or adaptive test. The sweep writes HTML and CSV files next to the XML. To inspect a single response call `motors.step_response("fixture_to_load", seed=209)` on the rotary fixture. To generate parameter sets without a simulation, call `list(sample_profiles(manifest, count=256, seed=42))` with the parsed JSON. The batch uses one continuous random stream. Use separate calls with each seed to reproduce the CSV exactly.
