"""
Created on 29 Dec 2026

@author: Bruno Beloff (bbeloff@me.com)

python -m unittest -v unit/operations/telemetry/test_telemetry_conf.py

https://realpython.com/python-testing/
https://www.jetbrains.com/help/pycharm/creating-tests.html
"""

import json
import unittest

from mrcs_core.data.json import JSONify
from mrcs_core.operations.telemetry.telemetry_conf import TelemetryConf
from mrcs_core.sys.host import Host
from mrcs_core.test_support.mrcs_test_case import MRCSTestCase


# --------------------------------------------------------------------------------------------------------------------

class TestTelemetryConf(MRCSTestCase):
    """
    Any existing telemetry_conf.json is saved before the tests are run, and restored when they are complete.
    """


    @classmethod
    def setUpClass(cls):
        cls.__saved_conf = TelemetryConf.load(Host) if TelemetryConf.exists(Host) else None


    @classmethod
    def tearDownClass(cls):
        if cls.__saved_conf:
            # noinspection unresolved-references
            cls.__saved_conf.save(Host)
        else:
            TelemetryConf.delete(Host)  # remove any file created by the tests


    # --------------------------------------------------------------------------------------------------------------------

    def test_construct(self):
        obj1 = TelemetryConf.default()
        self.assertEqual('TelemetryConf:{detection_speed_limit:25.0, transit_tolerance:0.1, '
                         'perform_corrections:True, reporting_interval:1000}', str(obj1))


    def test_construct_json(self):
        obj1 = TelemetryConf.default()
        jstr = JSONify.dumps(obj1)
        self.assertEqual('{"detection_speed_limit": 25.0, "transit_tolerance": 0.1, "perform_corrections": true, '
                         '"reporting_interval": 1000}', jstr)


    def test_construct_json_eq(self):
        obj1 = TelemetryConf.default()
        jstr = JSONify.dumps(obj1)
        obj2 = TelemetryConf.construct_from_jdict(json.loads(jstr))
        self.assertTrue(obj1 == obj2)


    def test_set_detection_speed_limit(self):
        obj1 = TelemetryConf.default()
        obj1.detection_speed_limit = 12.5
        self.assertEqual('TelemetryConf:{detection_speed_limit:12.5, transit_tolerance:0.1, '
                         'perform_corrections:True, reporting_interval:1000}', str(obj1))


    def test_set_transit_tolerance(self):
        obj1 = TelemetryConf.default()
        obj1.transit_tolerance = 0.25
        self.assertEqual('TelemetryConf:{detection_speed_limit:25.0, transit_tolerance:0.25, '
                         'perform_corrections:True, reporting_interval:1000}', str(obj1))


    def test_set_reporting_interval(self):
        obj1 = TelemetryConf.default()
        obj1.reporting_interval = 500
        self.assertEqual('TelemetryConf:{detection_speed_limit:25.0, transit_tolerance:0.1, '
                         'perform_corrections:True, reporting_interval:500}', str(obj1))


    def test_set_perform_corrections(self):
        obj1 = TelemetryConf.default()
        obj1.perform_corrections = False
        self.assertEqual('TelemetryConf:{detection_speed_limit:25.0, transit_tolerance:0.1, '
                         'perform_corrections:False, reporting_interval:1000}', str(obj1))


    def test_save_load(self):
        obj1 = TelemetryConf(12.5, 0.25, False, 500)
        self.assertNotEqual(TelemetryConf.default(), obj1)

        obj1.save(Host)
        self.assertTrue(TelemetryConf.exists(Host))

        obj2 = TelemetryConf.load(Host)
        self.assertEqual(obj1, obj2)


    def test_load_no_file(self):
        TelemetryConf.delete(Host)
        self.assertFalse(TelemetryConf.exists(Host))

        obj1 = TelemetryConf.load(Host)
        self.assertEqual(TelemetryConf.default(), obj1)


# --------------------------------------------------------------------------------------------------------------------

if __name__ == "__main__":
    unittest.main()
