"""
Created on 17 Jun 2026

@author: Bruno Beloff (bbeloff@me.com)

python -m unittest -v unit/equipment/block/test_block_report.py

https://realpython.com/python-testing/
https://www.jetbrains.com/help/pycharm/creating-tests.html
"""

import json
import unittest

from mrcs_core.equipment.block.block_address import BlockAddress
from mrcs_core.equipment.block.block_report import BlockReport
from mrcs_core.test_support.mrcs_test_case import MRCSTestCase


# --------------------------------------------------------------------------------------------------------------------

class TestBlockReport(MRCSTestCase):

    def test_block_report_status(self):
        jstr = ('{"type": "BlockVoltageReport", "id": {"addr": "5/6", "rid": 4660}, '
                '"voltage": "OCCUPIED_OVERLOAD_1", "rec": 123456.7891}')

        obj1 = BlockReport.construct_from_jdict(json.loads(jstr))
        self.assertEqual('BlockVoltageReport:{block_id:BlockID:{address:BlockAddress:{detector:5, channel:6}, '
                         'reporter_id:0x1234}, voltage:OCCUPIED_OVERLOAD_1, rec_time:123456.789}', str(obj1))


    def test_address(self):
        jstr = ('{"type": "BlockVoltageReport", "id": {"addr": "5/6", "rid": 4660}, '
                '"voltage": "OCCUPIED_OVERLOAD_1", "rec": 123456.7891}')

        obj1 = BlockReport.construct_from_jdict(json.loads(jstr))
        self.assertEqual(BlockAddress(5, 6), obj1.address)


    def test_block_report_occupancy(self):
        jstr = ('{"type": "BlockOccupancyReport", "id": {"addr": "5/6", "rid": 4660}, '
                '"group": 1, "occupants": [{"addr": 22136, "orientation": "BACKWARDS", "rec": 123456.789}]}')

        obj1 = BlockReport.construct_from_jdict(json.loads(jstr))
        self.assertEqual('BlockOccupancyReport:{block_id:BlockID:{address:BlockAddress:{detector:5, channel:6}, '
                         'reporter_id:0x1234}, occupant_group:1, occupants:[BlockOccupant:{mpu_address:22136, '
                         'orientation:BACKWARDS, rec_time:123456.789}]}', str(obj1))


    def test_bad_type(self):
        jstr = ('{"type": "JUNK", "id": {"addr": "5/6", "rid": 4660}, '
                '"group": 1, "occupants": [{"addr": 22136, "face": "FACE_BACKWARD"}]}')

        with self.assertRaises(TypeError):
            BlockReport.construct_from_jdict(json.loads(jstr))


# --------------------------------------------------------------------------------------------------------------------

if __name__ == "__main__":
    unittest.main()
