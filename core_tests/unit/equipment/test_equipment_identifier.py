"""
Created on 15 Nov 2025

@author: Bruno Beloff (bbeloff@me.com)

python -m unittest -v unit/equipment/test_equipment_identifier.py

https://realpython.com/python-testing/
https://www.jetbrains.com/help/pycharm/creating-tests.html
"""

import json
import unittest

from mrcs_core.equipment.equipment_identity import EquipmentIdentifier
from mrcs_core.test_support.mrcs_test_case import MRCSTestCase


# --------------------------------------------------------------------------------------------------------------------

class TestEquipmentIdentifier(MRCSTestCase):

    def test_construct_from_none_jdict(self):
        obj1 = EquipmentIdentifier.construct_from_jdict({})
        self.assertEqual(None, obj1)


    def test_construct_from_jdict(self):
        obj1 = EquipmentIdentifier.construct_from_jdict(json.loads('"BOS.01.02"'))
        self.assertEqual('EquipmentIdentifier:{equipment_type:BOS, sector_number:1, serial_number:2}', str(obj1))


    def test_eq(self):
        obj1 = EquipmentIdentifier.construct_from_jdict(json.loads('"BOS.01.02"'))
        obj2 = EquipmentIdentifier.construct_from_jdict(json.loads('"BOS.01.02"'))
        self.assertEqual(True, obj1 == obj2)


    def test_neq(self):
        obj1 = EquipmentIdentifier.construct_from_jdict(json.loads('"BOS.01.02"'))
        obj2 = EquipmentIdentifier.construct_from_jdict(json.loads('"BOS.01.03"'))
        self.assertEqual(False, obj1 == obj2)


    def test_lt(self):
        obj1 = EquipmentIdentifier.construct_from_jdict(json.loads('"BOS.01.02"'))
        obj2 = EquipmentIdentifier.construct_from_jdict(json.loads('"BOS.01.03"'))
        self.assertEqual(True, obj1 < obj2)


    def test_nlt(self):
        obj1 = EquipmentIdentifier.construct_from_jdict(json.loads('"BOS.01.03"'))
        obj2 = EquipmentIdentifier.construct_from_jdict(json.loads('"BOS.01.02"'))
        self.assertEqual(False, obj1 < obj2)


    def test_as_json(self):
        obj1 = EquipmentIdentifier.construct_from_jdict(json.loads('"BOS.01.02"'))
        self.assertEqual('BOS.001.002', obj1.as_json())


# --------------------------------------------------------------------------------------------------------------------

if __name__ == "__main__":
    unittest.main()
