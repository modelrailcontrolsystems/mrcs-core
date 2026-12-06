"""
Created on 6 Dec 2026

@author: Bruno Beloff (bbeloff@me.com)

python -m unittest -v unit/operations/telemetry/test_telemetry_status.py

https://realpython.com/python-testing/
https://www.jetbrains.com/help/pycharm/creating-tests.html
"""

import json
import unittest

from mrcs_core.data.json import JSONify
from mrcs_core.equipment.block.block_enums import BlockHeading
from mrcs_core.equipment.motive_power_unit.mpu_telemetry import MPUTelemetry
from mrcs_core.test_support.mrcs_test_case import MRCSTestCase


# --------------------------------------------------------------------------------------------------------------------

class TestMPUTelemetry(MRCSTestCase):

    def test_construct(self):
        obj1 = MPUTelemetry('MPU1', 'BLK1', 123, 37.5, BlockHeading.UP)
        self.assertEqual('MPUTelemetry:{mpu_label:MPU1, block_label:BLK1, position:123, speed:37.5, '
                         'heading:UP{1}}', str(obj1))


    def test_json(self):
        obj1 = MPUTelemetry('MPU1', 'BLK1', 123, 37.5, BlockHeading.UP)
        jstr = JSONify.dumps(obj1)
        self.assertEqual('{"type": "MPUTelemetry", "mpu_label": "MPU1", "block_label": "BLK1", '
                         '"position": 123, "speed": 37.5, "heading": "UP"}', jstr)


    def test_json_eq(self):
        obj1 = MPUTelemetry('MPU1', 'BLK1', 123, 37.5, BlockHeading.UP)
        jstr = JSONify.dumps(obj1)
        obj2 = MPUTelemetry.construct_from_jdict(json.loads(jstr))
        self.assertTrue(obj1 == obj2)


    def test_json_lt(self):
        obj1 = MPUTelemetry('MPU1', 'BLK1', 123, 37.5, BlockHeading.UP)
        obj2 = MPUTelemetry('MPU2', 'BLK1', 123, 37.5, BlockHeading.UP)
        self.assertTrue(obj1 < obj2)


    def test_update(self):
        obj1 = MPUTelemetry('MPU1', 'BLK1', 123, 37.5, BlockHeading.UP)
        obj1.update('BLK2', 12, 17.5, BlockHeading.UP)
        self.assertEqual('MPUTelemetry:{mpu_label:MPU1, block_label:BLK2, position:12, speed:63.0, '
                         'heading:UP{1}}', str(obj1))


# --------------------------------------------------------------------------------------------------------------------

if __name__ == "__main__":
    unittest.main()
