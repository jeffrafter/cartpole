import unittest
from pathlib import Path
import tempfile
import numpy as np
from free_swing import fit, read, analyze


class TestFreeSwing(unittest.TestCase):
    def test_noisy_decay(self):
        with tempfile.TemporaryDirectory() as root:
            path = Path(root) / "synthetic.csv"
            rng = np.random.default_rng(4)
            q, w = 1.55, 0.0
            inertia = 0.024113
            with path.open("w") as out:
                out.write("time_us,rawAngle\n")
                for i in range(12000):
                    if i > 300:
                        for _ in range(5):
                            w += 0.001 * (
                                -17.91 * np.sin(q)
                                - (0.0004 * w + 0.001 * np.sign(w)) / inertia
                            )
                            q += 0.001 * w
                    raw = (
                        round(693 - q * 4096 / (2 * np.pi) + rng.normal(0, 0.75)) % 4096
                    )
                    out.write(f"{(2**32 - 100000 + i * 5000) % 2**32},{raw}\n")
            report, *_ = fit(*read(path), inertia)
            analyze(path)
            self.assertAlmostEqual(report["viscous_Nm_s_rad"], 0.0004, delta=0.00004)
            self.assertAlmostEqual(report["coulomb_Nm"], 0.001, delta=0.0002)
            self.assertLess(report["held_out_peak_rmse_deg"], 1.0)
            self.assertTrue(path.with_suffix(".svg").exists())

    def test_no_motion(self):
        with self.assertRaises(ValueError):
            fit(np.arange(2000) * 0.005, np.zeros(2000), 0.024)

    def test_near_top(self):
        t = np.arange(0.0, 40.0, 0.005)
        q = np.empty_like(t)
        angle, w = np.radians(175), 0.0
        for i in range(len(t)):
            q[i] = angle
            for _ in range(5):
                w += 0.001 * (-17.91 * np.sin(angle) - 0.012 * w)
                angle += 0.001 * w
        report, *_ = fit(t, q, 0.024113)
        self.assertGreater(report["first_peak_deg"], 137)
        self.assertLess(report["held_out_peak_rmse_deg"], 1.0)
