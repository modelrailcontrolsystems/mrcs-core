"""
Created on 24 Sep 2026

@author: Bruno Beloff (bbeloff@me.com)

python -m unittest -v unit/layout/test_route.py

https://realpython.com/python-testing/
https://www.jetbrains.com/help/pycharm/creating-tests.html
"""

import json
import unittest

from mrcs_core.data.json import JSONify
from mrcs_core.layout.route.route import Route
from mrcs_core.test_support.mrcs_test_case import MRCSTestCase


# --------------------------------------------------------------------------------------------------------------------

class TestRoute(MRCSTestCase):

    @classmethod
    def __sample_prolog_route(cls):
        pdict = {'truth': True, 'Heading': 'down', 'Length': 2314,
                 'ConfOut': [('te01', 'p0'), ('te02', 'p0'), ('tw01', 'p0'), ('tw02', 'p0')],
                 'Route': [(('bs07', 'sg01'), 0), (('bs06', 'sg02'), 145), (('bs06', 'tw01'), 520),
                           (('bn06', 'tw02'), 724), (('bn06', 'sg01'), 910), (('bn05', 'sg01'), 973),
                           (('bn04', 'sg02'), 1347), (('bn04', 'te02'), 1408), (('bs02', 'te01'), 1612),
                           (('bs02', 'sg01'), 1798), (('bs01', 'sg01'), 2174)]}
        return pdict


    # ----------------------------------------------------------------------------------------------------------------

    def test_route_construct_from_prolog(self):
        pdict = self.__sample_prolog_route()
        obj1 = Route.construct_from_prolog(pdict)
        self.assertEqual('Route:{heading:DOWN{2}, length:2314, configuration:TurnoutConfiguration:'
                         '{positions:{TE01:P0, TE02:P0, TW01:P0, TW02:P0}}, waypoints:['
                         'Waypoint:{segment:SegmentLocation:{block_label:BS07, segment_label:SG01}, length:0}, '
                         'Waypoint:{segment:SegmentLocation:{block_label:BS06, segment_label:SG02}, length:145}, '
                         'Waypoint:{segment:SegmentLocation:{block_label:BS06, segment_label:TW01}, length:520}, '
                         'Waypoint:{segment:SegmentLocation:{block_label:BN06, segment_label:TW02}, length:724}, '
                         'Waypoint:{segment:SegmentLocation:{block_label:BN06, segment_label:SG01}, length:910}, '
                         'Waypoint:{segment:SegmentLocation:{block_label:BN05, segment_label:SG01}, length:973}, '
                         'Waypoint:{segment:SegmentLocation:{block_label:BN04, segment_label:SG02}, length:1347}, '
                         'Waypoint:{segment:SegmentLocation:{block_label:BN04, segment_label:TE02}, length:1408}, '
                         'Waypoint:{segment:SegmentLocation:{block_label:BS02, segment_label:TE01}, length:1612}, '
                         'Waypoint:{segment:SegmentLocation:{block_label:BS02, segment_label:SG01}, length:1798}, '
                         'Waypoint:{segment:SegmentLocation:{block_label:BS01, segment_label:SG01}, length:2174}]}',
                         str(obj1))


    def test_route_json(self):
        pdict = self.__sample_prolog_route()
        obj1 = Route.construct_from_prolog(pdict)
        jstr = JSONify.dumps(obj1)
        self.assertEqual('{"heading": "DOWN", "length": 2314, "conf": '
                         '{"TE01": "P0", "TE02": "P0", "TW01": "P0", "TW02": "P0"}, "waypoints": ['
                         '{"segment": "BS07.SG01", "length": 0}, {"segment": "BS06.SG02", "length": 145}, '
                         '{"segment": "BS06.TW01", "length": 520}, {"segment": "BN06.TW02", "length": 724}, '
                         '{"segment": "BN06.SG01", "length": 910}, {"segment": "BN05.SG01", "length": 973}, '
                         '{"segment": "BN04.SG02", "length": 1347}, {"segment": "BN04.TE02", "length": 1408}, '
                         '{"segment": "BS02.TE01", "length": 1612}, {"segment": "BS02.SG01", "length": 1798}, '
                         '{"segment": "BS01.SG01", "length": 2174}]}', jstr)


    def test_route_json_eq(self):
        pdict = self.__sample_prolog_route()
        obj1 = Route.construct_from_prolog(pdict)
        jstr = JSONify.dumps(obj1)
        obj2 = Route.construct_from_jdict(json.loads(jstr))
        self.assertEqual(obj1, obj2)


    def test_route_blocks(self):
        pdict = self.__sample_prolog_route()
        obj1 = Route.construct_from_prolog(pdict)
        self.assertEqual(['BS07', 'BS06', 'BN06', 'BN05', 'BN04', 'BS02', 'BS01'], obj1.block_labels())


    def test_route_next_block(self):
        pdict = self.__sample_prolog_route()
        obj1 = Route.construct_from_prolog(pdict)
        self.assertEqual('BS06', obj1.next_block_label('BS07'))


    def test_route_next_block_end(self):
        pdict = self.__sample_prolog_route()
        obj1 = Route.construct_from_prolog(pdict)
        self.assertEqual(None, obj1.next_block_label('BS01'))


    def test_route_next_block_nonexistant(self):
        pdict = self.__sample_prolog_route()
        obj1 = Route.construct_from_prolog(pdict)

        with self.assertRaises(KeyError):
            obj1.next_block_label('BS99')


# --------------------------------------------------------------------------------------------------------------------

if __name__ == "__main__":
    unittest.main()
