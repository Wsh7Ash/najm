import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "services" / "api"))
import core

class DomainTests(unittest.TestCase):
    def test_packet_validation_requires_synthetic_marker(self):
        packet = dict(core.SEED["telemetry"][0])
        packet["synthetic"] = False
        with self.assertRaises(ValueError):
            core.validate_telemetry_packet(packet)

    def test_ndvi_calculation_matches_expected_formula(self):
        self.assertEqual(core.calculate_ndvi(0.6, 0.2), 0.5)

    def test_raster_processing_keeps_grid_shape(self):
        ndvi = core.process_raster(core.SEED["raster"])
        self.assertEqual(len(ndvi), 2)
        self.assertEqual(len(ndvi[0]), 2)

if __name__ == "__main__":
    unittest.main()
