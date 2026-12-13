# Cartpole simulation

See [Controller profiles](CONTROLLERS.md) for velocity targets, impedance control, gain limits, response tests and seeded randomization. The raw motor examples below remain compatible.

Open [Cartpole NEMA](<../boundary/Cartpole NEMA.bdy>) after restarting the updated Boundary client. The Joints panel holds Cart travel (prismatic, mm), Pole pivot (revolute), and 122 fixed attachments. Use the cart offset to position the carriage. The previous document and assets are in backups/nema-before-joints. In assembly mode select a component, then open **Robot Export → Simulation & metadata**. Apply the settings and save the document. The base link stores the default export choices. Leave the export joint set to From assembly to use the native joints. Explicit simulation overrides affect exports only.

Use **File → Export → MuJoCo (MJCF)** for training or **URDF** for other robot tools. Export the full assembly. For rendering, clear **Dynamics only**. Cartpole-full.zip contains the earlier detailed simulation draft. Re-export for current geometry and native joint names. Extract with the meshes folder intact. Collisions are disabled on this draft because the rail and pivot constrain motion and the CAD contains overlapping fitted parts. Enable appropriate contact geometry before experimenting with collisions.

## Training

Load training.xml directly in MuJoCo. Leave both the cart and pole unlocked. The two generalized coordinates are slide displacement in meters and pole angle in radians. The corresponding velocities are in m/s and rad/s. Zero is centered with the pole hanging. Initialize the hinge near π for balancing. The motor accepts signed force in newtons. The pole is passive. The order of sensor readings is cart position, cart velocity, pole angle, pole angular velocity. For swing-up, sine and cosine of the angle avoid a discontinuity at the wrap point.

The training model uses a fixed rail and fuses rigid parts. Dynamics only omits all visual and collision geometry. Locking a joint fixes it at the saved pose and removes its action and sensors. URDF retains fixed links. The JSON companion records link names, settings, custom metadata, mass, local center of mass in meters, tensor components in kg m², and warnings. Joint origins in the JSON use mm and XYZW quaternions. The URDF root is the rail frame. Use its recorded root pose for CAD world alignment.

## Calibration priorities

1. Weigh the complete moving carriage and rotating pole separately. Current estimates are 0.276 kg and 0.167 kg. Correct individual component masses without counting an assembly total a second time. Nominal densities and quarter-ounce ballast labels are estimates. Mesh integration assumes closed solids and uniform density. Override the local center and full centroidal tensor together when using measurements.
2. Verify the pole balance point and free-swing period. Fit hinge damping and friction from decay. Both default to zero. Check the shaft axis and encoder sign against the physical assembly.
3. Replace the provisional ±0.35 m stroke, ±10 N direct force and 1 m/s URDF cart speed. The passive URDF hinge uses placeholder effort and velocity limits of 1. The direct force model omits stepper dynamics, belt compliance and latency.
4. Keep reward, termination, reset distribution and policy logic in the trainer. Custom JSON can store those settings, but the trainer must read them explicitly. URDF consumers also need their own actuator and sensor configuration.

Both MJCF profiles were tested in MuJoCo 3.17.0. Both URDF files were parsed with urdf-parser-py.

## Motor profiles

The saved Cart Base uses ideal force by default. Open **Robot Export → Simulation & metadata** on Cart Base to change the motor, fidelity, efficiency, reduction or belt settings. Use the motor housing's **Motor properties** to change motor-specific values. Blank overrides inherit the catalog. Enter a measured curve as ascending pairs of output rpm and N·m, for example `[[0, 2], [100, 1], [200, 0]]`. Apply settings, save the assembly and export again.

| Profile | Input for Cart_travel | Simulation |
| --- | --- | --- |
| [Ideal](training.xml) | Force, N | Fast policy training with the saved ±10 N cap |
| [Transmission](transmission.xml) | Force, N | Torque-speed envelope and belt conversion |
| [Electrical](electrical.xml) | Cumulative microstep position | Two winding currents, back EMF, bus and current limits |

Run the advanced profiles with [boundary_motor.py](boundary_motor.py) and the matching XML and XML.json in the same directory. Boundary also includes the helper for profiled ideal motors and writes it as `<name>.xml.motors.py`. Copy it as `boundary_motor.py` for this example. Loading MJCF alone gives the mechanical model, actuator bounds and reflected inertia where known. The Python helper supplies the speed and winding dynamics. URDF consumers must implement controller behavior using the companion JSON.

```python
import math
import mujoco
from boundary_motor import Motors

path = "electrical.xml"
model = mujoco.MjModel.from_xml_path(path)
data = mujoco.MjData(model)
motors = Motors(model, data, path)
for _ in range(10000):
    motors.step({"Cart_travel": round(400 * math.sin(5 * data.time))})
```

Each call includes one physics step. Reset the motor state with `motors.reset()` after resetting MuJoCo. Use one instance per environment. Run `uv run --with mujoco --with urdf-parser-py simulation/check_motors.py` from the project root to check all three profiles. The stepper model uses an assumed 12 V bus, 1.5 A phase limit, 16 microsteps, 20 teeth, 2 mm pitch and unit efficiency. It approximates sinusoidal winding control. It does not reproduce the A4988 switching waveform, thermal limits, elasticity or backlash. Use measured parameters before interpreting tracking error physically.

### RobStride

Insert the actuator from the Boundary library and mount the housing to the parent. Create a revolute joint from the parent to the moving output link. On that output link, select the actuator under **Motor driving this joint**. Keep external reduction at 1 for a direct connection. Do not enter the integrated gearbox twice. Use joint torque in N·m in all three modes. For QDD electrical mode the helper converts torque to an RMS current target and uses a balanced wye equivalent. This approximates the drive and omits vendor firmware, CAN timing and thermal behavior. The default effort cap uses rated torque. Peak ratings are reference data.

| Model | Rated / peak output N·m | Internal reduction | Nominal mass kg |
| --- | ---: | ---: | ---: |
| [RS02](../boundary/hardware/robstride-02.bdy) | 6 / 17 | 7.75 | 0.380 |
| [RS03](../boundary/hardware/robstride-03.bdy) | 20 / 60 | 9 | 0.900 |
| [RS05](../boundary/hardware/robstride-05.bdy) | 1.6 / 5.5 | 7.75 | 0.191 |

Use the installed revision's measured mass. Seeed lists different RS02 and RS03 masses. The library treats each actuator housing as one rigid component. Model the moving load separately. Supply actual rotor inertia in kg m² to add reflected armature. Unknown rotor inertia is omitted with a warning. The default speed envelope is approximate. The stepper uses winding impedance when data is available. QDD uses linear derating toward the no-load speed. A user-supplied torque curve takes precedence.

### Data flow

[The local catalog](../boundary/motors.json) stores revision, provenance and units. The RobStride records use the [manufacturer specification](https://files.seeedstudio.com/products/RobStride/%E7%81%B5%E8%B6%B3%E6%97%B6%E4%BB%A3%E4%BA%A7%E5%93%81%E8%A7%84%E6%A0%BC%E4%BB%8B%E7%BB%8D%20RobStride%20Product%20Specification%20Document%2020250626.pdf). The provisional SIMAX3D values use a [secondary comparison, Table 10](https://www.ece.ucf.edu/seniordesign/fa2020sp2021/g07/Senior%20Design%201%20Final%20Doc.pdf#page=73). Its 1.65 A figure differs from the project listing of 1.5 A. The resistance and torque constant are estimates.

After changing the catalog, run `bun tools/sync-motors.ts`. The hardware and STEP generators also run this sync. Restart the local registry to reload the catalog, then use Refresh Linked Components in Boundary. Per-instance calibration overrides survive refresh. STEP exports include a Boundary.Motors.v1 descriptive property with base64-encoded JSON. Single motor imports restore motor data. Flattened assembly imports preserve the manifest under metadata without assigning joints by guesswork. Other CAD tools may discard custom properties.

Use `bun tools/export-motor-examples.ts` to regenerate the six dynamics-only examples from the standalone assembly. This rewrites the examples and runtime. The script reads embedded geometry and Boundary asset sidecars.

### A4988 resolution

Set **Cart Base → Robot Export → Simulation & metadata → Stepper driver → A4988 → Step mode**. The driver setting belongs to this installed drive. The motor catalog supplies the full-step angle. The saved firmware uses GPIO 17, 16 and 4 for MS1, MS2 and MS3, respectively. All three are HIGH in the current 1/16 configuration. See the [firmware](../sketches/cartpole/cartpole.ino) and [A4988 selector table](https://www.pololu.com/product/1182#step-and-microstep-size).

With a 1.8° motor, 20 teeth, 2 mm pitch and no additional reduction, the belt travels 40 mm per shaft revolution. In 1/16 mode, 3,200 pulses command one revolution. That gives 80 pulses per millimeter. These are commanded increments. Real displacement depends on the motor, load, belt and current regulation. The firmware only explicitly drives the selector pins for 1/16 mode. Selecting a different mode in Boundary does not program the controller.

The electrical helper samples cumulative pulse count at each physics step. A command of +80 from zero asks for +1 mm with the saved settings. It does not reproduce each STEP edge or model live mode changes. The ideal and transmission profiles accept newtons and do not quantize force to microsteps. Do not multiply force limits by the subdivision.
