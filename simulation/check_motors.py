"""Run with uv run --with mujoco --with urdf-parser-py simulation/check_motors.py."""
import math
from pathlib import Path

import mujoco
from urdf_parser_py.urdf import URDF
from boundary_motor import Motors


for profile in ("training", "transmission", "electrical"):
    xml = Path(__file__).with_name(profile + ".xml")
    robot = URDF.from_xml_file(str(xml.with_suffix(".urdf")))
    assert len(robot.links) == 125
    model = mujoco.MjModel.from_xml_path(str(xml))
    data = mujoco.MjData(model)
    assert (model.nq, model.nu) == (2, 1)
    motors = Motors(model, data, xml)
    max_error = 0
    for k in range(round(2 / model.opt.timestep)):
        signal = math.sin(5 * data.time)
        command = round(400 * signal) if profile == "electrical" else signal
        motors.step({"Cart_travel": command})
        assert all(map(math.isfinite, data.qpos))
        if profile == "electrical":
            resolution = motors.axes["Cart_travel"][1]["drive"]["resolution"]
            target = command * resolution["mmPerPulse"] / 1000
            max_error = max(max_error, abs(target - data.qpos[0]))
    assert abs(data.qpos[0]) > 1e-7
    print(profile, data.time, data.qpos)
    if profile == "electrical":
        print("Peak simulated tracking error (mm)", max_error * 1000)
        assert max_error < 0.00025
