import unittest
import numpy as np
from coriolis_projectile import (
    SimulationConfig, coriolis_acceleration, centrifugal_acceleration,
    simulate_with_rotation, simulate_reference,
)

class MechanicsTests(unittest.TestCase):
    def test_coriolis_does_no_work(self):
        v = np.array([1., 2., 3.])
        omega = np.array([0., 0.2, 0.3])
        self.assertAlmostEqual(float(np.dot(v, coriolis_acceleration(v, omega))), 0.0)
        np.testing.assert_allclose(coriolis_acceleration(v, omega), -2*np.cross(omega,v))

    def test_centrifugal_direction(self):
        np.testing.assert_allclose(centrifugal_acceleration(np.array([2.,0.,0.]), np.array([0.,0.,3.])), [18.,0.,0.])

    def test_zero_rotation_recovers_reference(self):
        cfg = SimulationConfig(earth_angular_speed=0.0)
        times, pos, vel, distance = simulate_with_rotation(cfg)
        ref_pos, ref_vel = simulate_reference(cfg, len(times)-1)
        np.testing.assert_allclose(pos, ref_pos, atol=1e-12)
        np.testing.assert_allclose(vel, ref_vel, atol=1e-12)
        self.assertTrue(np.isfinite(distance))
        self.assertGreater(distance,0)
        self.assertLessEqual(pos[-1,2], cfg.earth_radius)

if __name__ == "__main__":
    unittest.main()
