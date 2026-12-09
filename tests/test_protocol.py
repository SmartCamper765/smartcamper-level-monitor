import unittest
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'custom_components' / 'smartcamper_level_monitor'))
from protocol import Reading, parse_live

class ProtocolTests(unittest.TestCase):
    def test_positive(self):
        self.assertEqual(parse_live(bytes([1, 0, 125, 1, 0, 250, 90])), Reading(1.25, 2.5, 90))
    def test_negative(self):
        self.assertEqual(parse_live(bytes([0, 0, 125, 0, 0, 250, 90])), Reading(-1.25, -2.5, 90))
    def test_invalid(self):
        for packet in (b"", bytes([2,0,0,1,0,0,90]), bytes([1,255,255,1,0,0,90]), bytes([1,0,0,1,0,0,101])):
            self.assertIsNone(parse_live(packet))
