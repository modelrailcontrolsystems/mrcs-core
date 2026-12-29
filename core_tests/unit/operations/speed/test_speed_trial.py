"""
Created on 25 Oct 2025

@author: Bruno Beloff (bbeloff@me.com)

python -m unittest -v unit/operations/speed/test_speed_trial.py

https://realpython.com/python-testing/
https://www.jetbrains.com/help/pycharm/creating-tests.html
https://stackoverflow.com/questions/8047736/how-to-load-data-from-a-file-for-a-unit-test-in-python
"""

import json
import unittest

from mrcs_core.data.csv import CSV
from mrcs_core.data.iso_datetime import ISODatetime
from mrcs_core.data.json import JSONify
from mrcs_core.data.scale import Scale
from mrcs_core.navigation.navigation import Heading
from mrcs_core.operations.speed.speed_run import SpeedRun
from mrcs_core.operations.speed.speed_trial import SpeedTrial
from mrcs_core.sys.host import Host
from mrcs_core.test_support.mrcs_test_case import MRCSTestCase


# --------------------------------------------------------------------------------------------------------------------

class TestSpeedTrial(MRCSTestCase):
    __CSV_FILENAME = 'test_TEST00_BS05.csv'


    @classmethod
    def tearDownClass(cls):
        cls.remove_scratch_file(cls.__CSV_FILENAME)


    @classmethod
    def __sample_run_1(cls):
        now = ISODatetime.construct_from_jdict('2026-10-25T08:55:38.234Z')
        return SpeedRun(Scale.N, 500, Heading.UP, 5, 12.125, 7.1, 17.123, now)


    @classmethod
    def __sample_run_2(cls):
        now = ISODatetime.construct_from_jdict('2026-10-25T08:56:38.234Z')
        return SpeedRun(Scale.N, 500, Heading.UP, 15, 12.125, 7.1, 10.123, now)


    @classmethod
    def __sample_run_3(cls):
        now = ISODatetime.construct_from_jdict('2026-10-25T08:56:38.234Z')
        return SpeedRun(Scale.N, 500, Heading.UP, 25, 27.125, 18.8, 5.123, now)


    @classmethod
    def __sample_trial_1(cls):
        runs = [cls.__sample_run_1(), cls.__sample_run_2()]
        return SpeedTrial('TEST00', 'BS05', *runs)


    # ----------------------------------------------------------------------------------------------------------------

    def test_construct(self):
        obj1 = self.__sample_trial_1()
        self.assertEqual('SpeedTrial:{name:TEST00_BS05, mpu_label:TEST00, block_label:BS05, runs:[SpeedRun:'
                         '{scale:N{148}, distance:500, heading:UP{1}, throttle:5, average_reported_speed:12.125, '
                         'average_world_kph_speed:7.1, elapsed_time:17.123, model_ms_speed:0.029, '
                         'world_kph_speed:15.5, world_mph_speed:9.6, '
                         'test_time:ISODatetime:{2026-10-25T08:55:38.234+00:00}}, SpeedRun:'
                         '{scale:N{148}, distance:500, heading:UP{1}, throttle:15, average_reported_speed:12.125, '
                         'average_world_kph_speed:7.1, elapsed_time:10.123, model_ms_speed:0.049, '
                         'world_kph_speed:26.1, world_mph_speed:16.2, '
                         'test_time:ISODatetime:{2026-10-25T08:56:38.234+00:00}}]}', str(obj1))


    def test_add_run(self):
        obj1 = SpeedTrial('TEST00', 'BS05')
        obj1.add_run(self.__sample_run_3())
        self.assertEqual('SpeedTrial:{name:TEST00_BS05, mpu_label:TEST00, block_label:BS05, runs:[SpeedRun:'
                         '{scale:N{148}, distance:500, heading:UP{1}, throttle:25, average_reported_speed:27.125, '
                         'average_world_kph_speed:18.8, elapsed_time:5.123, model_ms_speed:0.098, '
                         'world_kph_speed:52.2, world_mph_speed:32.4, '
                         'test_time:ISODatetime:{2026-10-25T08:56:38.234+00:00}}]}', str(obj1))


    def test_json(self):
        obj1 = self.__sample_trial_1()
        jstr = JSONify.dumps(obj1)
        self.assertEqual('{"mpu_label": "TEST00", "block_label": "BS05", "runs": [{"scale": "N", "distance": 500, '
                         '"heading": "UP", "throttle": 5, "ars": 12.125, "awks": 7.1, "elapsed": 17.123, '
                         '"model_ms_speed": 0.029, "world_kph_speed": 15.5, "world_mph_speed": 9.6, "test_time": '
                         '"2026-10-25T08:55:38.234+00:00"}, {"scale": "N", "distance": 500, "heading": "UP", '
                         '"throttle": 15, "ars": 12.125, "awks": 7.1, "elapsed": 10.123, "model_ms_speed": 0.049, '
                         '"world_kph_speed": 26.1, "world_mph_speed": 16.2, "test_time": '
                         '"2026-10-25T08:56:38.234+00:00"}]}', jstr)


    def test_json_eq(self):
        obj1 = self.__sample_trial_1()
        jstr = JSONify.dumps(obj1)
        obj2 = SpeedTrial.construct_from_jdict(json.loads(jstr))
        self.assertTrue(obj1 == obj2)


    def test_persistence(self):
        obj1 = self.__sample_trial_1()
        obj1.save(Host)
        obj2 = SpeedTrial.load(Host, obj1.name)
        self.assertTrue(obj1 == obj2)


    def test_normalisation(self):
        # two runs at throttle 20 are averaged - the run that did not move is ignored
        now = ISODatetime.construct_from_jdict('2026-12-27T14:33:43.909Z')
        runs = [SpeedRun(Scale.N, 500, Heading.UP, 5, 4.0, 6.9, 40.588, now),
                SpeedRun(Scale.N, 500, Heading.UP, 1, 0.0, 0.0, 0.001, now),
                SpeedRun(Scale.N, 500, Heading.UP, 20, 15.166, 24.366, 10.697, now),
                SpeedRun(Scale.N, 500, Heading.DOWN, 20, 15.78, 25.347, 10.742, now)]
        obj1 = SpeedTrial('TEST00', 'BS05', *runs)

        curve = obj1.normalisation()
        self.assertEqual('{"points": [{"ars": 4.0, "world_kph_speed": 6.4}, '
                         '{"ars": 15.473, "world_kph_speed": 25.0}]}', JSONify.dumps(curve))


    def test_csv(self):
        abs_ref_filename = self.data_path(self.__CSV_FILENAME)
        abs_new_filename = self.scratch_path(self.__CSV_FILENAME)
        obj1 = self.__sample_trial_1()
        jdict = JSONify.as_jdict(obj1.runs)
        CSV.write(jdict, filename=abs_new_filename)  # , filename=abs_new_filename

        f = open(abs_ref_filename)
        ref = f.readlines()
        f.close()

        f = open(abs_new_filename)
        new = f.readlines()
        f.close()

        self.assertEqual(ref, new)


# --------------------------------------------------------------------------------------------------------------------

if __name__ == "__main__":
    unittest.main()
