"""
Created on 11 Jun 2026

@author: Bruno Beloff (bbeloff@me.com)

python -m unittest -v unit/equipment/track/test_track_state.py

https://realpython.com/python-testing/
https://www.jetbrains.com/help/pycharm/creating-tests.html
"""

import json
import unittest

from mrcs_core.data.json import JSONify
from mrcs_core.equipment.track.track_enums import TrackMode
from mrcs_core.equipment.track.track_report import TrackReport
from mrcs_core.test_support.mrcs_test_case import MRCSTestCase


# --------------------------------------------------------------------------------------------------------------------

class TestTrackReport(MRCSTestCase):

    def test_track(self):
        mode = TrackMode.POWER_ON
        obj1 = TrackReport(mode)
        self.assertEqual(mode, obj1.mode)


    def test_track_str(self):
        mode = TrackMode.POWER_ON
        obj1 = TrackReport(mode)
        self.assertEqual('TrackReport:{mode:POWER_ON{0x01}}', str(obj1))


    def test_mode_is_no_power(self):
        no_power = [mode for mode in TrackMode if mode.is_no_power()]
        self.assertEqual([TrackMode.POWER_OFF, TrackMode.SHORT_CIRCUIT], no_power)


    def test_turnout_is_valid(self):
        mode = TrackMode.UNKNOWN
        obj1 = TrackReport(mode)
        self.assertEqual(True, obj1.is_unknown)


    def test_turnout_jstr(self):
        mode = TrackMode.SHORT_CIRCUIT
        obj1 = TrackReport(mode)
        jstr = JSONify.dumps(obj1)
        self.assertEqual('{"type": "TrackReport", "mode": "SHORT_CIRCUIT"}', jstr)


    def test_turnout_jstr_eq(self):
        mode = TrackMode.POWER_OFF
        obj1 = TrackReport(mode)
        jstr = JSONify.dumps(obj1)
        obj2 = TrackReport.construct_from_jdict(json.loads(jstr))
        self.assertEqual(obj1, obj2)


# --------------------------------------------------------------------------------------------------------------------

if __name__ == "__main__":
    unittest.main()
