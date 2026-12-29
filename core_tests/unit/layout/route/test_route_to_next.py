"""
Created on 13 Dec 2026

@author: Bruno Beloff (bbeloff@me.com)

python -m unittest -v unit/layout/route/test_route_to_next.py

https://realpython.com/python-testing/
https://www.jetbrains.com/help/pycharm/creating-tests.html
"""

import json
import unittest

from mrcs_core.data.json import JSONify
from mrcs_core.layout.route.route_to_next import RouteToNext
from mrcs_core.test_support.mrcs_test_case import MRCSTestCase


# --------------------------------------------------------------------------------------------------------------------

class TestRouteToNext(MRCSTestCase):

    @classmethod
    def __sample_prolog_route_to_next(cls):
        pdict = {'truth': True, 'Heading': 'up', 'Length': 571, 'Next': ('bn04', 'te02'),
                 'ConfOut': [('te02', 'p0'), ('te01', 'p0')]}
        return pdict


    # ----------------------------------------------------------------------------------------------------------------

    def test_route_to_next_construct_from_prolog(self):
        pdict = self.__sample_prolog_route_to_next()
        obj1 = RouteToNext.construct_from_prolog(pdict)
        self.assertEqual('RouteToNext:{heading:UP{1}, length:571, configuration:TurnoutConfiguration:{positions:'
                         '{TE02:P0, TE01:P0}}, next_location:SegmentLocation:{block_label:BN04, segment_label:TE02}}',
                         str(obj1))


    def test_route_to_next_construct_from_prolog_unconstrained(self):
        pdict = {'truth': True, 'Heading': 'down', 'Length': 145, 'Next': ('bs06', 'sg02'), 'ConfOut': []}
        obj1 = RouteToNext.construct_from_prolog(pdict)
        self.assertEqual('RouteToNext:{heading:DOWN{2}, length:145, configuration:TurnoutConfiguration:{positions:'
                         '{}}, next_location:SegmentLocation:{block_label:BS06, segment_label:SG02}}',
                         str(obj1))


    def test_route_to_next_construct_from_prolog_terminal(self):
        pdict = {'truth': True, 'Heading': 'down', 'Length': 140, 'Next': 'none', 'ConfOut': []}
        obj1 = RouteToNext.construct_from_prolog(pdict)
        self.assertEqual('RouteToNext:{heading:DOWN{2}, length:140, configuration:TurnoutConfiguration:{positions:'
                         '{}}, next_location:None}', str(obj1))


    def test_route_to_next_json_terminal(self):
        pdict = {'truth': True, 'Heading': 'down', 'Length': 140, 'Next': 'none', 'ConfOut': []}
        obj1 = RouteToNext.construct_from_prolog(pdict)
        jstr = JSONify.dumps(obj1)
        self.assertEqual('{"heading": "DOWN", "length": 140, "conf": {}, "next": null}', jstr)

        obj2 = RouteToNext.construct_from_jdict(json.loads(jstr))
        self.assertEqual(obj1, obj2)


    def test_route_to_next_json(self):
        pdict = self.__sample_prolog_route_to_next()
        obj1 = RouteToNext.construct_from_prolog(pdict)
        jstr = JSONify.dumps(obj1)
        self.assertEqual('{"heading": "UP", "length": 571, "conf": {"TE01": "P0", "TE02": "P0"}, "next": "BN04.TE02"}',
                         jstr)


    def test_route_to_next_json_eq(self):
        pdict = self.__sample_prolog_route_to_next()
        obj1 = RouteToNext.construct_from_prolog(pdict)
        jstr = JSONify.dumps(obj1)
        obj2 = RouteToNext.construct_from_jdict(json.loads(jstr))
        self.assertEqual(obj1, obj2)


# --------------------------------------------------------------------------------------------------------------------

if __name__ == "__main__":
    unittest.main()
