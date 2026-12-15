"""Run from simulation with python -m unittest test_hardware."""

import unittest
import math
import numpy as np
import mujoco as mj
from hardware import Drive
from train import ROOT, dynamics


class TrialTests(unittest.TestCase):
    def setUp(self):
        self.model, self.limits = dynamics(ROOT / "Cartpole_NEMA.xml")

    def drive(self, seed):
        return Drive(self.model, mj.MjData(self.model), self.limits, seed)

    def test_isolation(self):
        mass = self.model.body_mass.copy()
        first = self.drive(4)
        second = self.drive(5)
        np.testing.assert_array_equal(mass, self.model.body_mass)
        self.assertFalse(np.array_equal(first.model.body_mass, second.model.body_mass))
        self.assertGreater(first.model.dof_damping[1], self.model.dof_damping[1])

    def test_repeatable_noise_and_wrap(self):
        first, second = self.drive(1), self.drive(1)
        for angle in [math.tau - 0.001, 0, 0.001]:
            for drive in [first, second]:
                drive.data.qpos[1] = angle
            sample = first.observe()
            self.assertEqual(sample, second.observe())
            self.assertLess(abs(sample[-1]), 1)

    def test_motion_caps(self):
        drive = self.drive(7)
        for _ in range(60):
            self.assertTrue(drive.step(20))
        self.assertAlmostEqual(drive.peak_speed, self.limits.speed)
        self.assertLessEqual(drive.peak_force, self.limits.force)

    def test_manual_push_and_recovery(self):
        from collections import deque
        from swingup import POLICY, episode, load_policy, NAMES

        policy = load_policy(POLICY, self.limits)
        weights = [policy["swing"][name] for name in NAMES] + policy["balance"]
        queue = deque()
        angles = []

        def draw(data):
            if abs(data.time - 10) < 0.001:
                queue.append(0.55)
            if data.time > 10:
                angles.append(abs(math.remainder(data.qpos[1] - math.pi, math.tau)))
            return True

        result = episode(
            self.model, self.limits, weights, horizon=30, manual=queue, draw=draw
        )
        self.assertFalse(queue)
        self.assertGreater(max(angles), self.limits.guard)
        self.assertGreater(result.centered, 2.0)
        self.assertLess(result.peak_cart, self.limits.travel)
