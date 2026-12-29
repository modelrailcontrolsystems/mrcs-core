"""
Created on 7 Nov 2026

@author: Bruno Beloff (bbeloff@me.com)

python -m unittest -v unit/data/test_scale.py

https://realpython.com/python-testing/
https://www.jetbrains.com/help/pycharm/creating-tests.html
"""

import unittest

from mrcs_core.data.scale import Conv, Gauge, Scale
from mrcs_core.test_support.mrcs_test_case import MRCSTestCase


# --------------------------------------------------------------------------------------------------------------------

class TestConv(MRCSTestCase):

    def test_metres_to_kilometres(self):
        self.assertEqual(1.0, round(1000 * Conv.METRES_TO_KILOMETRES, 7))


    def test_metres_to_miles(self):
        # 1 mile = 1609.344 metres
        self.assertEqual(1.0, round(1609.344 * Conv.METRES_TO_MILES, 6))


    # ----------------------------------------------------------------------------------------------------------------

    def test_ms(self):
        self.assertEqual(10.0, Conv.ms(36.0))


    def test_ms_rounded(self):
        self.assertEqual(27.778, Conv.ms(100.0))


    def test_ms_zero(self):
        self.assertEqual(0.0, Conv.ms(0.0))


    def test_ms_roundtrip(self):
        for kph in [0.0, 5.0, 36.0, 100.0, 125.5, 200.0]:
            ms = Conv.ms(kph)
            self.assertEqual(kph, round(ms * 3.6, 2))


# --------------------------------------------------------------------------------------------------------------------

class TestGauge(MRCSTestCase):

    def test_gauge_values(self):
        self.assertEqual([45, 76, 120, 148], [gauge.value for gauge in Gauge.items()])


    def test_gauge_contains(self):
        self.assertTrue(76 in Gauge)
        self.assertFalse(87 in Gauge)


    def test_gauge_construct_from_value(self):
        self.assertEqual(Gauge.OO, Gauge(76))


    # ----------------------------------------------------------------------------------------------------------------

    def test_gauge_kilometres(self):
        self.assertEqual(0.1, round(Gauge.OO.world_kilometres(1.0), 7))


    def test_gauge_kilometres_n(self):
        self.assertEqual(1.5, round(Gauge.N.world_kilometres(10.0), 7))


    def test_gauge_kilometres_zero(self):
        self.assertEqual(0.0, Gauge.OO.world_kilometres(0.0))


    def test_gauge_miles(self):
        self.assertEqual(0.0, round(Gauge.OO.world_miles(1.0), 7))


    def test_gauge_miles_one_world_mile(self):
        # one world-world mile in OO is 1609.344 / 76 model metres
        self.assertEqual(1.0, round(Gauge.OO.world_miles(1609.344 / 76), 6))


# --------------------------------------------------------------------------------------------------------------------

class TestScale(MRCSTestCase):

    def test_scale_values(self):
        self.assertEqual([45, 76, 87, 120, 148], [scale.value for scale in Scale.items()])


    def test_scale_contains(self):
        self.assertTrue(87 in Scale)
        self.assertFalse(100 in Scale)


    def test_scale_construct_from_value(self):
        self.assertEqual(Scale.HO, Scale(87))


    # ----------------------------------------------------------------------------------------------------------------

    def test_scale_kph(self):
        self.assertEqual(273.6, round(Scale.OO.world_kph_speed(1.0), 7))


    def test_scale_kph_ho(self):
        self.assertEqual(313.2, round(Scale.HO.world_kph_speed(1.0), 7))


    def test_scale_kph_zero(self):
        self.assertEqual(0.0, Scale.OO.world_kph_speed(0.0))


    def test_scale_mph(self):
        self.assertEqual(170.0, round(Scale.OO.world_mph_speed(1.0), 7))


    def test_scale_mph_n(self):
        self.assertEqual(33.1, round(Scale.N.world_mph_speed(0.1), 7))


    def test_scale_model_ms(self):
        self.assertEqual(0.1, round(Scale.N.model_ms_speed(53.28), 7))


    def test_scale_model_ms_zero(self):
        self.assertEqual(0.0, Scale.N.model_ms_speed(0.0))


    def test_scale_model_ms_unrounded(self):
        # at N scale, 1 mm/s is 0.533 world kph - rounding to the mm/s would give 0.017 m/s here
        self.assertEqual(0.017267, round(Scale.N.model_ms_speed(9.2), 6))


    def test_scale_model_ms_roundtrip(self):
        for scale in Scale.items():
            for world_kph_speed in [1.4, 9.2, 10.2, 17.1, 23.1, 119.6]:
                with self.subTest(scale=scale, world_kph_speed=world_kph_speed):
                    model_ms_speed = scale.model_ms_speed(world_kph_speed)
                    self.assertEqual(world_kph_speed, scale.world_kph_speed(model_ms_speed))


# --------------------------------------------------------------------------------------------------------------------

if __name__ == "__main__":
    unittest.main()
