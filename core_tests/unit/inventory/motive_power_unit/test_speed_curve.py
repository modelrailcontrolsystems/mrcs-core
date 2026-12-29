"""
Created on 4 Oct 2026

@author: Bruno Beloff (bbeloff@me.com)

python -m unittest -v unit/inventory/motive_power_unit/test_speed_curve.py

https://realpython.com/python-testing/
https://www.jetbrains.com/help/pycharm/creating-tests.html
"""

import json
import unittest

from mrcs_core.data.json import JSONify
from mrcs_core.inventory.motive_power_unit.speed_curve import SpeedCurve, SpeedCurvePoint
from mrcs_core.test_support.mrcs_test_case import MRCSTestCase


# --------------------------------------------------------------------------------------------------------------------

class TestSpeedCurve(MRCSTestCase):

    @staticmethod
    def __sample_curve():
        # from a DB59 speed trial - deliberately out of order
        return SpeedCurve(SpeedCurvePoint(8.0, 12.3), SpeedCurvePoint(4.0, 6.4),
                          SpeedCurvePoint(15.566, 25.2), SpeedCurvePoint(12.0, 18.1))


    # ----------------------------------------------------------------------------------------------------------------

    def test_point_construct(self):
        obj1 = SpeedCurvePoint(4.0, 6.4)
        self.assertEqual('SpeedCurvePoint:{ars:4.0, world_kph_speed:6.4}', str(obj1))


    def test_point_lt(self):
        self.assertTrue(SpeedCurvePoint(4.0, 6.4) < SpeedCurvePoint(8.0, 12.3))


    def test_curve_construct(self):
        obj1 = self.__sample_curve()
        self.assertEqual('SpeedCurve:{points:[SpeedCurvePoint:{ars:4.0, world_kph_speed:6.4}, '
                         'SpeedCurvePoint:{ars:8.0, world_kph_speed:12.3}, '
                         'SpeedCurvePoint:{ars:12.0, world_kph_speed:18.1}, '
                         'SpeedCurvePoint:{ars:15.566, world_kph_speed:25.2}]}', str(obj1))


    def test_curve_construct_too_few_points(self):
        with self.assertRaises(ValueError):
            SpeedCurve(SpeedCurvePoint(4.0, 6.4))


    def test_curve_construct_duplicate_ars(self):
        with self.assertRaises(ValueError):
            SpeedCurve(SpeedCurvePoint(4.0, 6.4), SpeedCurvePoint(4.0, 6.5))


    def test_curve_jstr(self):
        obj1 = SpeedCurve(SpeedCurvePoint(4.0, 6.4), SpeedCurvePoint(8.0, 12.3))
        jstr = JSONify.dumps(obj1)
        self.assertEqual('{"points": [{"ars": 4.0, "world_kph_speed": 6.4}, '
                         '{"ars": 8.0, "world_kph_speed": 12.3}]}', jstr)


    def test_curve_jstr_eq(self):
        obj1 = self.__sample_curve()
        jstr = JSONify.dumps(obj1)
        obj2 = SpeedCurve.construct_from_jdict(json.loads(jstr))
        self.assertTrue(obj1 == obj2)


    def test_curve_construct_from_none(self):
        self.assertIsNone(SpeedCurve.construct_from_jdict(None))


    def test_curve_world_kph_speed(self):
        obj1 = self.__sample_curve()

        cases = [
            (0, 0.0),       # stationary
            (1, 2.0),       # below the first point - the first segment is extended
            (4, 6.4),       # on a point
            (6, 9.4),       # interpolated - first segment
            (10, 15.2),     # interpolated - third segment
            (12, 18.1),     # on a point
            (14, 22.1),     # interpolated - last segment
            (20, 34.0),     # beyond the last point - the last segment is extended
        ]

        for reported_speed, expected in cases:
            with self.subTest(reported_speed=reported_speed):
                self.assertEqual(expected, obj1.world_kph_speed(reported_speed))


    def test_curve_world_kph_speed_not_negative(self):
        # the first segment extended below the first point would give a negative speed
        obj1 = SpeedCurve(SpeedCurvePoint(10.0, 5.0), SpeedCurvePoint(20.0, 25.0))
        self.assertEqual(0.0, obj1.world_kph_speed(1))


# --------------------------------------------------------------------------------------------------------------------

if __name__ == "__main__":
    unittest.main()
