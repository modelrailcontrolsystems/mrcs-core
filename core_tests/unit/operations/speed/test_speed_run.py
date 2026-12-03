"""
Created on 25 Oct 2025

@author: Bruno Beloff (bbeloff@me.com)

python -m unittest -v unit/operations/speed/test_speed_run.py

https://realpython.com/python-testing/
https://www.jetbrains.com/help/pycharm/creating-tests.html
https://stackoverflow.com/questions/8047736/how-to-load-data-from-a-file-for-a-unit-test-in-python
"""

import json
import time
import unittest

from mrcs_core.data.iso_datetime import ISODatetime
from mrcs_core.data.json import JSONify
from mrcs_core.data.scale import Scale
from mrcs_core.equipment.block.block_enums import BlockHeading
from mrcs_core.equipment.motive_power_unit.mpu_enums import MPUDirection
from mrcs_core.equipment.motive_power_unit.mpu_functions import MPUFunctions
from mrcs_core.equipment.motive_power_unit.mpu_status import MPUStatus
from mrcs_core.operations.speed.speed_log import SpeedLog
from mrcs_core.operations.speed.speed_run import SpeedRun
from mrcs_core.test_support.mrcs_test_case import MRCSTestCase


# --------------------------------------------------------------------------------------------------------------------

class TestSpeedRun(MRCSTestCase):

    @staticmethod
    def __mpu_status(reported_speed: int, actual_speed: float):
        return MPUStatus('A', 1, MPUFunctions([]), 10, reported_speed, actual_speed,
                         MPUDirection.FORWARD)


    @classmethod
    def __sample_run_1(cls):
        now = ISODatetime.construct_from_jdict('2026-10-25T08:55:38.234Z')
        return SpeedRun(Scale.N, 500, BlockHeading.UP, 5, 12.125, 7.1, 17.123, now)


    @classmethod
    def __sample_run_2(cls):
        now = ISODatetime.construct_from_jdict('2026-10-25T08:55:38.234Z')
        return SpeedRun(Scale.N, 500, BlockHeading.UP, 4, 12.125, 7.1, 17.123, now)


    @classmethod
    def __sample_run_3(cls):
        now = ISODatetime.construct_from_jdict('2026-10-25T08:55:38.235Z')
        return SpeedRun(Scale.N, 500, BlockHeading.UP, 5, 12.125, 7.1, 17.123, now)


    # ----------------------------------------------------------------------------------------------------------------

    def test_construct(self):
        obj1 = self.__sample_run_1()
        self.assertEqual('SpeedRun:{scale:N{148}, distance:500, direction:UP{1}, throttle:5, '
                         'average_reported_speed:12.125, average_actual_speed:7.1, elapsed_time:17.123, '
                         'model_ms_speed:0.029, real_kph_speed:15.5, real_mph_speed:9.6, '
                         'test_time:ISODatetime:{2026-10-25T08:55:38.234+00:00}}', str(obj1))


    def test_eq(self):
        obj1 = self.__sample_run_1()
        obj2 = self.__sample_run_1()
        self.assertTrue(obj1 == obj2)


    def test_lt_1(self):
        obj1 = self.__sample_run_1()
        obj2 = self.__sample_run_2()
        self.assertFalse(obj1 < obj2)


    def test_lt_2(self):
        obj1 = self.__sample_run_1()
        obj2 = self.__sample_run_3()
        self.assertTrue(obj1 < obj2)


    def test_json(self):
        obj1 = self.__sample_run_1()
        self.assertEqual('{"scale": "N", "distance": 500, "direction": "UP", "throttle": 5, "ars": 12.125, '
                         '"aas": 7.1, "elapsed": 17.123, "model_ms_speed": 0.029, "real_kph_speed": 15.5, '
                         '"real_mph_speed": 9.6, "test_time": "2026-10-25T08:55:38.234+00:00"}', JSONify.dumps(obj1))


    def test_json_eq(self):
        obj1 = self.__sample_run_1()
        jstr = JSONify.dumps(obj1)
        obj2 = SpeedRun.construct_from_jdict(json.loads(jstr))
        self.assertTrue(obj1 == obj2)


    def test_actual_speed(self):
        obj1 = self.__sample_run_1()
        self.assertEqual(0.029, obj1.model_ms_speed)


    def test_construct_from_log(self):
        obj1 = SpeedLog.start(self.__mpu_status(30, 16.5))
        time.sleep(1)
        obj1.mark(self.__mpu_status(30, 16.5))
        obj2 = SpeedRun.construct(Scale.N, 500, BlockHeading.UP, 11, obj1)
        self.assertEqual(500, obj2.distance)
        self.assertEqual(11, obj2.throttle)
        self.assertEqual(30.0, obj2.average_reported_speed)
        self.assertGreaterEqual(obj2.elapsed_time, 1.00)
        self.assertLess(obj2.elapsed_time, 1.10)


# --------------------------------------------------------------------------------------------------------------------

if __name__ == "__main__":
    unittest.main()
