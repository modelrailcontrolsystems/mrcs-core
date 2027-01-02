"""
Created on 6 Jun 2026

@author: Bruno Beloff (bbeloff@me.com)

python -m unittest -v unit/equipment/motive_power_unit/test_mpu_configuration_report.py

https://realpython.com/python-testing/
https://www.jetbrains.com/help/pycharm/creating-tests.html
"""

import json
import unittest

from mrcs_core.data.json import JSONify
from mrcs_core.equipment.motive_power_unit.mpu_functions import MPUFunctions
from mrcs_core.equipment.motive_power_unit.mpu_status import MPUStatus
from mrcs_core.navigation.navigation import Direction
from mrcs_core.test_support.mrcs_test_case import MRCSTestCase


# --------------------------------------------------------------------------------------------------------------------

class TestMPUStatus(MRCSTestCase):

    @staticmethod
    def __sample_mpu_status():
        label = 'EMR Class 08'
        mpu_address = 3
        functions = MPUFunctions([True, False, True])
        throttle = 12
        reported_speed = 7
        world_kph_speed = 3.5
        direction = Direction.REVERSE
        rec_time = 1234.5678

        return MPUStatus(label, mpu_address, functions, throttle, reported_speed, world_kph_speed, direction, rec_time)


    def test_mpu_status_str(self):
        obj1 = self.__sample_mpu_status()
        self.assertEqual('MPUStatus:{label:EMR Class 08, mpu_address:3, functions:+-+, throttle:12, '
                         'reported_speed:7, world_kph_speed:3.5, direction:REVERSE{1}, rec_time:1234.568}', str(obj1))


    def test_mpu_status_json(self):
        obj1 = self.__sample_mpu_status()
        jstr = JSONify.dumps(obj1)
        self.assertEqual('{"type": "MPUStatus", "label": "EMR Class 08", "addr": 3, "functions": "+-+", '
                         '"throttle": 12, "reported_speed": 7, "world_kph_speed": 3.5, "direction": "REVERSE", '
                         '"rec": 1234.568}', jstr)


    def test_mpu_status_json_eq(self):
        obj1 = self.__sample_mpu_status()
        jstr = JSONify.dumps(obj1)
        obj2 = MPUStatus.construct_from_jdict(json.loads(jstr))
        self.assertEqual(obj1, obj2)


    def test_mpu_status_json_lt(self):
        obj1 = self.__sample_mpu_status()
        jstr = JSONify.dumps(obj1)
        obj2 = MPUStatus.construct_from_jdict(json.loads(jstr))
        self.assertFalse(obj1 < obj2)


# --------------------------------------------------------------------------------------------------------------------

if __name__ == "__main__":
    unittest.main()
