import unittest
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "custom_components" / "smartcamper_level_monitor"))
from leveling import wheel_lifts

class LevelingTests(unittest.TestCase):
    def test_level(self):
        self.assertEqual(wheel_lifts(0, 0, 400, 200), dict.fromkeys(("FL","FR","RL","RR"), 0))
    def test_pitch(self):
        lifts = wheel_lifts(1, 0, 400, 200)
        self.assertEqual(lifts["FL"], 0)
        self.assertAlmostEqual(lifts["RL"], 6.982, places=2)
        self.assertEqual(lifts["RL"], lifts["RR"])
    def test_roll(self):
        lifts = wheel_lifts(0, 1, 400, 200)
        self.assertEqual(lifts["FR"], 0)
        self.assertAlmostEqual(lifts["FL"], 3.491, places=2)
    def test_combined(self):
        lifts = wheel_lifts(1, 1, 400, 200)
        self.assertEqual(lifts["FR"], 0)
        self.assertEqual(max(lifts, key=lifts.get), "RL")
    def test_reverse(self):
        self.assertEqual(wheel_lifts(-1,-1,400,200)["RL"], 0)
    def test_invalid(self):
        for args in [(45,0,400,200),(0,0,0,200),(float("nan"),0,400,200)]:
            with self.assertRaises(ValueError):
                wheel_lifts(*args)

    def test_unequal_track(self):
        lifts = wheel_lifts(0, 1, 400, 200, 160)
        self.assertAlmostEqual(lifts["FL"], 3.491, places=2)
        self.assertAlmostEqual(lifts["RR"], 0.349, places=2)
        self.assertAlmostEqual(lifts["RL"], 3.142, places=2)
