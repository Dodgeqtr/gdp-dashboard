"""Exercise the real Streamlit script without reading the repository CSV."""
from pathlib import Path
import unittest
from unittest.mock import patch

import pandas as pd
import streamlit as st
from streamlit.testing.v1 import AppTest

APP = Path(__file__).resolve().parents[1] / "streamlit_app.py"
YEARS = [str(year) for year in range(1960, 2023)]


def synthetic_data(countries):
    return pd.DataFrame(
        [[country] + [1_000_000_000 + index * 10_000_000 for index in range(len(YEARS))]
         for country in countries],
        columns=["Country Code", *YEARS],
    )


class DashboardTests(unittest.TestCase):
    def setUp(self):
        st.cache_data.clear()

    def run_app(self, countries):
        # The script's real reshape, filtering, and rendering run; only file input is mocked.
        with patch("pandas.read_csv", return_value=synthetic_data(countries)):
            return AppTest.from_file(str(APP), default_timeout=15).run()

    def test_normal_default_set(self):
        countries = ["DEU", "FRA", "GBR", "BRA", "MEX", "JPN"]
        app = self.run_app(countries)
        self.assertFalse(app.exception)
        self.assertEqual(app.multiselect[0].value, countries)
        self.assertEqual(len(app.metric), 6)

    def test_nondefault_country(self):
        app = self.run_app(["TST"])
        self.assertFalse(app.exception)
        self.assertEqual(app.multiselect[0].value, ["TST"])
        self.assertEqual(len(app.metric), 1)

    def test_no_selection(self):
        countries = ["DEU"]
        with patch("pandas.read_csv", return_value=synthetic_data(countries)):
            app = AppTest.from_file(str(APP), default_timeout=15).run()
            app.multiselect[0].set_value([]).run()
        self.assertFalse(app.exception)
        self.assertTrue(any("Select at least one country" in x.value for x in app.warning))
        self.assertEqual(len(app.metric), 0)

    def test_empty_data(self):
        app = self.run_app([])
        self.assertFalse(app.exception)
        self.assertTrue(any("No countries" in x.value for x in app.warning))
        self.assertEqual(len(app.metric), 0)
