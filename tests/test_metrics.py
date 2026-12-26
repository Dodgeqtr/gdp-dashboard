import unittest
from src.metrics import format_gdp_metric

class GDPMetricTests(unittest.TestCase):
    def test_normal(self):
        self.assertEqual(format_gdp_metric(1_000_000_000, 2_000_000_000), ("2B", "2.00x", "normal"))
    def test_missing_previous(self):
        self.assertEqual(format_gdp_metric(float("nan"), 2_000_000_000), ("2B", "n/a", "off"))
    def test_missing_current(self):
        self.assertEqual(format_gdp_metric(2_000_000_000, float("nan")), ("n/a", "n/a", "off"))
    def test_zero_previous(self):
        self.assertEqual(format_gdp_metric(0, 2_000_000_000), ("2B", "n/a", "off"))
    def test_missing_both(self):
        self.assertEqual(format_gdp_metric(None, None), ("n/a", "n/a", "off"))

    def test_none_previous_preserves_current_value(self):
        self.assertEqual(format_gdp_metric(None, 2_000_000_000), ("2B", "n/a", "off"))

    def test_invalid_previous_preserves_current_value(self):
        self.assertEqual(format_gdp_metric("missing", 2_000_000_000), ("2B", "n/a", "off"))

    def test_overflowing_growth_never_displays_infinity(self):
        self.assertEqual(format_gdp_metric(1e-300, 2e9), ("2B", "n/a", "off"))
