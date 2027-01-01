"""
Created on 3 Jul 2026

@author: Bruno Beloff (bbeloff@me.com)

python -m unittest -v unit/equipment/block/test_block_status.py

https://realpython.com/python-testing/
https://www.jetbrains.com/help/pycharm/creating-tests.html
"""

import json
import unittest

from mrcs_core.data.json import JSONify
from mrcs_core.equipment.block.block_address import BlockAddress
from mrcs_core.equipment.block.block_enums import BlockVoltage
from mrcs_core.equipment.block.block_occupant import BlockOccupant
from mrcs_core.equipment.block.block_status import BlockStatus
from mrcs_core.navigation.navigation import Heading, Orientation
from mrcs_core.test_support.mrcs_test_case import MRCSTestCase


# --------------------------------------------------------------------------------------------------------------------

class TestBlockStatus(MRCSTestCase):

    @staticmethod
    def __sample_block_status():
        label = 'N01'
        address = BlockAddress(5, 6)
        heading = Heading.UP
        voltage = BlockVoltage.OCCUPIED_WITH_VOLTAGE
        voltage_rec_time = 123456.7891
        occupant_rec_time = 123456.7891

        occupants = [BlockOccupant(0x1234, Orientation.FORWARDS, occupant_rec_time),
                     BlockOccupant(0x4567, Orientation.FORWARDS, occupant_rec_time)]

        return BlockStatus(label, address, heading, voltage, voltage_rec_time, *occupants)


    def test_block_status_str(self):
        obj1 = self.__sample_block_status()
        self.assertEqual('BlockStatus:{label:N01, address:BlockAddress:{detector:5, channel:6}, heading:UP, '
                         'voltage:OCCUPIED_WITH_VOLTAGE{0x1100}, rec_time:123456.789, occupants:['
                         'BlockOccupant:{mpu_address:4660, orientation:FORWARDS, rec_time:123456.789}, '
                         'BlockOccupant:{mpu_address:17767, orientation:FORWARDS, rec_time:123456.789}]}', str(obj1))


    def test_block_status_address(self):
        obj1 = self.__sample_block_status()
        self.assertEqual(BlockAddress(5, 6), obj1.address)


    def test_block_status_as_json(self):
        obj1 = self.__sample_block_status()
        jdict = obj1.as_json()
        self.assertEqual(BlockAddress(5, 6), jdict['addr'])


    def test_block_occupation_report_jstr(self):
        obj1 = self.__sample_block_status()
        jstr = JSONify.dumps(obj1)
        self.assertEqual('{"type": "BlockStatus", "label": "N01", "addr": "5/6", "heading": "UP", "voltage": '
                         '"OCCUPIED_WITH_VOLTAGE", "rec": 123456.789, "occupants": ['
                         '{"addr": 4660, "orientation": "FORWARDS", "rec": 123456.789}, '
                         '{"addr": 17767, "orientation": "FORWARDS", "rec": 123456.789}]}', jstr)


    def test_block_occupation_report_jstr_eq(self):
        obj1 = self.__sample_block_status()
        jstr = JSONify.dumps(obj1)
        obj2 = BlockStatus.construct_from_jdict(json.loads(jstr))
        self.assertEqual(BlockAddress(5, 6), obj2.address)
        self.assertEqual(obj1, obj2)


    def test_block_status_eq(self):
        obj1 = self.__sample_block_status()
        self.assertEqual(obj1, self.__sample_block_status())
        rec_time = 123456.7891
        occupants = obj1.occupants

        # Different label
        self.assertNotEqual(obj1, BlockStatus('N99', BlockAddress(5, 6), Heading.UP,
                                              BlockVoltage.OCCUPIED_WITH_VOLTAGE, rec_time, *occupants))

        # Different address
        self.assertNotEqual(obj1, BlockStatus('N01', BlockAddress(5, 7), Heading.UP,
                                              BlockVoltage.OCCUPIED_WITH_VOLTAGE, rec_time, *occupants))

        # Different heading
        self.assertNotEqual(obj1, BlockStatus('N01', BlockAddress(5, 6), Heading.UNASSIGNED,
                                              BlockVoltage.OCCUPIED_WITH_VOLTAGE, rec_time, *occupants))

        # Different voltage
        self.assertNotEqual(obj1, BlockStatus('N01', BlockAddress(5, 6), Heading.UP,
                                              BlockVoltage.UNKNOWN, rec_time, *occupants))

        # Different occupants
        self.assertNotEqual(obj1, BlockStatus('N01', BlockAddress(5, 6), Heading.UP,
                                              BlockVoltage.OCCUPIED_WITH_VOLTAGE, rec_time, occupants[0]))

        # Occupant order is not significant
        self.assertEqual(obj1, BlockStatus('N01', BlockAddress(5, 6), Heading.UP,
                                           BlockVoltage.OCCUPIED_WITH_VOLTAGE, rec_time, *reversed(occupants)))

        # Different type / None
        self.assertNotEqual(obj1, None)
        self.assertNotEqual(obj1, 'N01')


    def test_block_occupation_report_jstr_lt(self):
        obj1 = self.__sample_block_status()
        jstr = JSONify.dumps(obj1)
        obj2 = BlockStatus.construct_from_jdict(json.loads(jstr))
        self.assertFalse(obj1 < obj2)


# --------------------------------------------------------------------------------------------------------------------

if __name__ == "__main__":
    unittest.main()
