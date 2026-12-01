"""
Created on 13 Jun 2026

@author: Bruno Beloff (bbeloff@me.com)

python -m unittest -v unit/equipment/block/test_block_occupancy_report.py

https://realpython.com/python-testing/
https://www.jetbrains.com/help/pycharm/creating-tests.html
"""

import json
import unittest

from mrcs_core.data.json import JSONify
from mrcs_core.equipment.block.block_address import BlockAddress
from mrcs_core.equipment.block.block_enums import BlockOccupantFacing
from mrcs_core.equipment.block.block_id import BlockID
from mrcs_core.equipment.block.block_occupant import BlockOccupant
from mrcs_core.equipment.block.block_report import BlockOccupancyReport


# --------------------------------------------------------------------------------------------------------------------

class TestBlockOccupancyReport(unittest.TestCase):

    @staticmethod
    def __sample_block_occupancy_report():
        address = BlockAddress(5, 6)
        reporter_id = 0x1234
        block_id = BlockID(address, reporter_id)

        occupant_group = 1
        occupants = [BlockOccupant(0x5678, BlockOccupantFacing.FACING_BACKWARDS)]

        return BlockOccupancyReport(block_id, occupant_group, occupants)


    def test_block_occupation_report_str(self):
        self.maxDiff = None
        obj1 = self.__sample_block_occupancy_report()
        self.assertEqual('BlockOccupancyReport:{block_id:BlockID:{address:BlockAddress:{detector:5, channel:6}, '
                         'reporter_id:0x1234}, occupant_group:1, occupants:[BlockOccupant:{mpu_address:22136, '
                         'facing:FACING_BACKWARDS}]}', str(obj1))


    def test_block_occupation_report_address(self):
        obj1 = self.__sample_block_occupancy_report()
        self.assertEqual(BlockAddress(5, 6), obj1.address)


    def test_block_occupation_report_is_not_empty_tail(self):
        obj1 = self.__sample_block_occupancy_report()
        self.assertFalse(obj1.is_empty_tail)


    def test_block_occupation_report_first_group_empty_is_not_empty_tail(self):
        block_id = BlockID(BlockAddress(5, 6), 0x1234)
        obj1 = BlockOccupancyReport(block_id, 1, [])
        self.assertFalse(obj1.is_empty_tail)


    def test_block_occupation_report_is_empty_tail(self):
        block_id = BlockID(BlockAddress(5, 6), 0x1234)
        obj1 = BlockOccupancyReport(block_id, 2, [])
        self.assertTrue(obj1.is_empty_tail)


    def test_block_occupation_report_jstr(self):
        obj1 = self.__sample_block_occupancy_report()
        jstr = JSONify.dumps(obj1)
        self.assertEqual('{"type": "BlockOccupancyReport", "id": {"addr": "5/6", "rid": 4660}, "group": 1, '
                         '"occupants": [{"addr": 22136, "facing": "FACING_BACKWARDS"}]}', jstr)


    def test_block_occupation_report_jstr_eq(self):
        obj1 = self.__sample_block_occupancy_report()
        jstr = JSONify.dumps(obj1)
        obj2 = BlockOccupancyReport.construct_from_jdict(json.loads(jstr))
        self.assertEqual(obj1, obj2)


# --------------------------------------------------------------------------------------------------------------------

if __name__ == "__main__":
    unittest.main()
