# Calibrated Cartpole NEMA

This folder is self-contained. Run these commands inside it. The recommended policy is **rail-policy.json**, which combines the retrained swing controller with earlier braking. The intermediate swingup-policy.json uses the old braking rule and crossed the software limit in 10 of 100 near-end tests.

```sh
uv run --no-project --with mujoco mjpython swingup.py --replay --policy rail-policy.json
uv run --no-project --with mujoco mjpython swingup.py --interactive --policy rail-policy.json
uv run --no-project --with mujoco python validate.py --policy rail-policy.json
```

In interactive mode, J/L apply light pushes and U/O apply strong ones. The export folder contains a host-verified C++ source library built from the rail policy. Hardware behavior is untested.

## Reproduce training

Use a working copy because these commands replace the local trained files.

```sh
uv run --no-project --with mujoco python train.py --headless
uv run --no-project --with mujoco python swingup.py --headless --rounds 6
uv run --no-project --with mujoco python rail.py --train
uv run --no-project --with mujoco python validate.py --policy rail-policy.json
uv run --no-project --with mujoco python export_policy.py --policy rail-policy.json --check
```

The simulation reads measured pivot coefficients from pivot.json and frozen firmware constants from limits.txt. The two recordings and original fitter are archived in original.zip alongside this version in the project. The coefficients represent viscous damping in N·m·s/rad, dry friction in N·m and quadratic drag in N·m·s²/rad². These replace the old randomized pivot damping. Motion limits and the remaining hardware uncertainties are unchanged.

The validation CSV records 100 trials per scenario. Passing requires all scheduled pushes, at least five seconds of final balance and the last two seconds within 20 mm of center. The near-end scenario adds three pushes and up to 20 ms of command delay. Its pass criterion differs from the two-push test.

## Experimental low-motion candidate

The separate quiet-policy.json changes the balance gains and moves predictive braking from a 32 mm reserve to 80 mm. The software travel limit remains unchanged. The installed library and original rail-policy.json stay separate. The quiet-export folder contains a host-tested candidate for comparison. A physical right switch hit and sustained oscillation remain unresolved.

Run these from this folder. Add `--train` to quiet.py to regenerate the candidate.

```sh
uv run --no-project --with mujoco mjpython swingup.py --policy quiet-policy.json --interactive
uv run --no-project --with mujoco python quiet.py
uv run --no-project --with mujoco python steady_check.py
uv run --no-project --with mujoco python validate.py --policy quiet-policy.json
uv run --no-project --with mujoco python export_policy.py --policy quiet-policy.json --out quiet-export --check
```

The training penalty weights position, speed and acceleration over the last three seconds and penalizes peak-to-peak travel. The paired launch comparison measures the last five seconds of successful 20 s trials. The upright-only check varies added command delay from 0 to 45 ms in 5 ms steps, recording peak-to-peak motion separately from falls. These delays are hypotheses. Validate physical position against pulse counts and measure command timing before relying on the simulated margin.

## First-pass catch experiment

The catch candidate preserves quiet-policy.json balance gains and rail parameters. It tunes only the six swing parameters. The training score rewards a sustained first approach, penalizes additional turns, braking after approach and high cart and pole speeds at entry.

```sh
uv run --no-project --with mujoco python catch.py --train
uv run --no-project --with mujoco python validate.py --policy catch-policy.json
uv run --no-project --with mujoco mjpython swingup.py --replay --policy catch-policy.json
uv run --no-project --with mujoco python export_policy.py --policy catch-policy.json --out catch-export --check
```

Omit --train to repeat the comparison with the saved candidate. catch-comparison.csv records 100 matched disturbance seeds with positive and negative kicks. Each trial has a constant simulated encoder offset of up to ±0.18° and 0–20 ms of added command delay. These are stress assumptions. The test uses the simulated angular velocity sign at entry. The mapping to the observer's view depends on which side they face.

Entry means within 15° of upright. Leaving the 20° window ends an approach. A first-pass success has just one approach and finishes a 20 s trial with at least 3 s balanced and the final second within 20 mm of center. Turns count full rotations between approaches. Standard validation uses the deployed kick direction, stricter final hold requirements and separate seeds. No directional correction has been applied to the encoder or driver.
