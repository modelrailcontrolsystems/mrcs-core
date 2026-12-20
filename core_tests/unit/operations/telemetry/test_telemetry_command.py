"""
Created on 18 Dec 2026

@author: Bruno Beloff (bbeloff@me.com)

python -m unittest -v unit/operations/telemetry/test_telemetry_command.py

https://realpython.com/python-testing/
https://www.jetbrains.com/help/pycharm/creating-tests.html
"""

import json
import unittest

from mrcs_core.data.json import JSONify
from mrcs_core.operations.telemetry.telemetry_command import TelemetryCommand
from mrcs_core.test_support.mrcs_test_case import MRCSTestCase


# --------------------------------------------------------------------------------------------------------------------

class TestTelemetryCommand(MRCSTestCase):

    # --------------------------------------------------------------------------------------------------------------------

    def test_construct_PLACE(self):
        obj1 = TelemetryCommand.construct_PLACE('MPU1', 'BLK1', 12, response_required=False)
        self.assertEqual('TelemetryCommand:{action:PLACE, response_required:False, kwargs:{mpu_label: MPU1, '
                         'block_label: BLK1, offset: 12}}', str(obj1))


    def test_construct_LIST_ALL(self):
        obj1 = TelemetryCommand.construct_LIST_ALL(response_required=False)
        self.assertEqual('TelemetryCommand:{action:LIST_ALL, response_required:False, kwargs:{}}', str(obj1))


    def test_construct_DELETE(self):
        obj1 = TelemetryCommand.construct_DELETE('MPU1', response_required=False)
        self.assertEqual('TelemetryCommand:{action:DELETE, response_required:False, kwargs:{mpu_label: MPU1}}',
                         str(obj1))


    def test_construct_json(self):
        obj1 = TelemetryCommand.construct_PLACE('MPU1', 'BLK1', 12, response_required=False)
        print(JSONify.dumps(obj1, indent=4))
        jstr = JSONify.dumps(obj1)
        self.assertEqual('{"type": "TelemetryCommand", "action": "PLACE", "response_required": false, '
                         '"kwargs": {"mpu_label": "MPU1", "block_label": "BLK1", "offset": 12}}', jstr)


    def test_construct_json_eq(self):
        obj1 = TelemetryCommand.construct_PLACE('MPU1', 'BLK1', 12, response_required=False)
        jstr = JSONify.dumps(obj1)
        obj2 = TelemetryCommand.construct_from_jdict(json.loads(jstr))
        self.assertTrue(obj1 == obj2)


# --------------------------------------------------------------------------------------------------------------------

if __name__ == "__main__":
    unittest.main()
