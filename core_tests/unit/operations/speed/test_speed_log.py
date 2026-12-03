"""
Created on 25 Oct 2025

@author: Bruno Beloff (bbeloff@me.com)

python -m unittest -v unit/operations/speed/test_speed_log.py

https://realpython.com/python-testing/
https://www.jetbrains.com/help/pycharm/creating-tests.html
https://stackoverflow.com/questions/8047736/how-to-load-data-from-a-file-for-a-unit-test-in-python
"""

import time
import unittest

from mrcs_core.equipment.motive_power_unit.mpu_enums import MPUDirection
from mrcs_core.equipment.motive_power_unit.mpu_functions import MPUFunctions
from mrcs_core.equipment.motive_power_unit.mpu_status import MPUStatus
from mrcs_core.operations.speed.speed_log import SpeedLog
from mrcs_core.test_support.mrcs_test_case import MRCSTestCase


# --------------------------------------------------------------------------------------------------------------------

class TestSpeedLog(MRCSTestCase):

    @staticmethod
    def __mpu_status(reported_speed: int, actual_speed: float):
        return MPUStatus('A', 1, MPUFunctions([]), 10, reported_speed, actual_speed,
                         MPUDirection.FORWARD)


    def test_construct(self):
        obj1 = SpeedLog.start(self.__mpu_status(0, 0.0))
        self.assertEqual(1, len(obj1))


    def test_run_1(self):
        obj1 = SpeedLog.start(self.__mpu_status(30, 16.5))
        time.sleep(1)
        obj1.mark(self.__mpu_status(30, 16.5))
        self.assertEqual(30, obj1.average_reported_speed)
        self.assertEqual(16.5, obj1.average_actual_speed)


    def test_run_2(self):
        obj1 = SpeedLog.start(self.__mpu_status(30, 16.5))
        time.sleep(1)
        obj1.mark(self.__mpu_status(30, 16.5))
        time.sleep(1)
        obj1.mark(self.__mpu_status(40, 22.7))
        self.assertEqual(35, round(obj1.average_reported_speed, 0))


    def test_run_3(self):
        obj1 = SpeedLog.start(self.__mpu_status(0, 0.0))
        time.sleep(1)
        obj1.mark(self.__mpu_status(30, 16.5))
        time.sleep(1)
        obj1.mark(self.__mpu_status(40, 22.7))
        time.sleep(1)
        obj1.mark(self.__mpu_status(50, 28.6))
        self.assertEqual(40, round(obj1.average_reported_speed, 0))


# --------------------------------------------------------------------------------------------------------------------

if __name__ == "__main__":
    unittest.main()
