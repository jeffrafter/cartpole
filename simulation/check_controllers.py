"""Exercise the exported host controller in MuJoCo without connecting to hardware."""

import json
from pathlib import Path
import mujoco
from boundary_motor import Motors, sample_profiles

root = Path(__file__).parent


def load(path):
    model = mujoco.MjModel.from_xml_path(str(path))
    data = mujoco.MjData(model)
    return Motors(model, data, path)


def run():
    for mode in ["training", "transmission", "electrical"]:
        m = load(root / (mode + ".xml"))
        assert m.profiles["Cart_travel"]["mode"] == "velocity"
        for k in range(round(0.25 / m.model.opt.timestep)):
            obs = m.policy_step({"Cart_travel": 0.025})
        print(mode, obs)
        assert 0 < obs["Cart_travel"]["position"] < 0.025
        assert "Pole_pivot" in obs
        for k in range(round(0.15 / m.model.opt.timestep)):
            m.policy_step({})
        assert m.data.ctrl[0] == 0
    reports = {}
    for path in sorted((root / "controllers").glob("*.xml")):
        m = load(path)
        name = next(iter(m.axes))
        samples = list(sample_profiles(m.manifest, 256, 42))
        assert len({p[name]["kp"] for p in samples}) == 256
        m.reset(seed=42)
        assert m.profiles == samples[0]
        assert all(8 <= p[name]["kp"] <= 12 for p in samples)
        m.reset()
        result = m.step_response(name)
        assert m.data.time == 0 and result["metrics"]["steadyError"] < 0.01
        reports[path.stem] = result
        print(path.stem, result["metrics"])
        # Deliberately request excessive gains and effort to check bounds.
        c = m.profiles[name]
        c.update(mode="adaptive", derateStart=50.0, derateStop=80.0, latencyMs=4.0)
        servo = m.servos[name]
        servo.actions = ["position", "velocity", "feedforward", "kp", "kd"]
        action = {name: [0.2, 0.0, 0.0, 1e5, 1e5]}
        m.policy_step(action)
        assert m.data.ctrl[0] == 0
        m.policy_step(action)
        assert m.data.ctrl[0] == 0
        m.policy_step(action)
        assert 0 < m.data.ctrl[0] < 0.2
        action[name][2] = 1e3
        for _ in range(5):
            m.policy_step(action, {name: 65})
        assert abs(m.data.ctrl[0] - 0.5 * m.axes[name][1]["effort"]) < 1e-7
        m.policy_step(action, {name: 80})
        assert m.data.ctrl[0] == 0
        try:
            m.policy_step({name: [1]})
        except ValueError:
            pass
        else:
            raise AssertionError("Wrong action length accepted")
    return reports


if __name__ == "__main__":
    results = run()
    if len(results) != 4:
        raise RuntimeError("Regenerate test loads with bun tools/controller-bench.ts")
    (root / "controllers" / "responses.json").write_text(
        json.dumps(
            {k: {f: r[f] for f in ["metrics", "passed"]} for k, r in results.items()},
            indent=2,
        )
        + "\n"
    )
