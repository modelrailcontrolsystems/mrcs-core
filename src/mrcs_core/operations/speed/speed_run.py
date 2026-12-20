"""
Created on 25 Oct 2026

@author: Bruno Beloff (bbeloff@me.com)

The summary record of a single run along a track block
{
    "scale": "N",
    "distance": 500,
    "heading": "UP",
    "throttle": 5,
    "ars": 12.125,
    "awks": 7.1,
    "elapsed": 17.123,
    "model_ms_speed": 0.029,
    "world_kph_speed": 15.5,
    "world_mph_speed": 9.6,
    "test_time": "2026-10-25T08:55:38.234+00:00"
}
"""

from collections import OrderedDict
from typing import Any, Self

from mrcs_core.data.iso_datetime import ISODatetime
from mrcs_core.data.json import JSONable
from mrcs_core.data.scale import Scale
from mrcs_core.navigation.navigation import Heading
from mrcs_core.operations.speed.speed_log import SpeedLog


# --------------------------------------------------------------------------------------------------------------------

class SpeedRun(JSONable):
    """
    The summary record of a single run along a track block
    """


    @classmethod
    def construct(cls, scale: Scale, distance: int, heading: Heading, throttle: int, log: SpeedLog) -> Self:
        time = ISODatetime.now()

        return cls(scale, distance, heading, throttle, log.average_reported_speed, log.average_world_kph_speed,
                   log.total_elapsed_time, time)


    @classmethod
    def construct_from_jdict(cls, jdict) -> Self:
        scale = Scale[jdict.get('scale')]  # may raise KeyError

        distance = int(jdict.get('distance'))
        heading = Heading[jdict.get('heading')]
        throttle = int(jdict.get('throttle'))
        average_reported_speed = float(jdict.get('ars'))
        average_world_kph_speed = None if jdict.get('awks') is None else float(jdict.get('awks'))
        elapsed_time = jdict.get('elapsed')

        test_time = ISODatetime.construct_from_jdict(jdict.get('test_time'))

        return cls(scale, distance, heading, throttle, average_reported_speed, average_world_kph_speed,
                   elapsed_time, test_time)


    # ----------------------------------------------------------------------------------------------------------------

    def __init__(self, scale: Scale, distance: int, heading: Heading, throttle: int,
                 average_reported_speed: float, average_world_kph_speed: float | None,
                 elapsed_time: float, test_time: ISODatetime):
        self.__scale = scale
        self.__distance = distance  # millimetres
        self.__heading = heading
        self.__throttle = throttle
        self.__average_reported_speed = average_reported_speed  # MPU decoder speed units
        self.__average_world_kph_speed = average_world_kph_speed  # Kph
        self.__elapsed_time = elapsed_time  # seconds
        self.__test_time = test_time  # ISO datetime


    def __eq__(self, other: Any):
        try:
            return (
                    self.scale == other.scale and self.distance == other.distance and
                    self.heading == other.heading and self.throttle == other.throttle and
                    self.average_reported_speed == other.average_reported_speed and
                    self.average_world_kph_speed == other.average_world_kph_speed and
                    self.elapsed_time == other.elapsed_time and self.test_time == other.test_time)
        except (AttributeError, TypeError):
            return False


    def __lt__(self, other: Any):
        if self.throttle < other.throttle:
            return True

        if self.throttle > other.throttle:
            return False

        return self.test_time < other.test_time


    # ----------------------------------------------------------------------------------------------------------------

    def as_json(self, **kwargs):
        jdict = OrderedDict()

        jdict['scale'] = self.scale

        jdict['distance'] = self.distance
        jdict['heading'] = self.heading
        jdict['throttle'] = self.throttle
        jdict['ars'] = self.average_reported_speed
        jdict['awks'] = self.average_world_kph_speed
        jdict['elapsed'] = self.elapsed_time

        jdict['model_ms_speed'] = self.model_ms_speed
        jdict['world_kph_speed'] = self.world_kph_speed
        jdict['world_mph_speed'] = self.world_mph_speed

        jdict['test_time'] = self.test_time

        return jdict


    # ----------------------------------------------------------------------------------------------------------------

    @property
    def model_ms_speed(self) -> float:
        return round((self.distance / 1000) / self.elapsed_time, 3)  # metres per second


    @property
    def world_kph_speed(self) -> float:
        return self.scale.world_kph_speed(self.model_ms_speed)


    @property
    def world_mph_speed(self) -> float:
        return self.scale.world_mph_speed(self.model_ms_speed)


    # ----------------------------------------------------------------------------------------------------------------

    @property
    def scale(self):
        return self.__scale


    @property
    def distance(self):
        return self.__distance


    @property
    def heading(self):
        return self.__heading


    @property
    def throttle(self):
        return self.__throttle


    @property
    def average_reported_speed(self):
        return round(self.__average_reported_speed, 3)


    @property
    def average_world_kph_speed(self):
        return None if self.__average_world_kph_speed is None else round(self.__average_world_kph_speed, 3)


    @property
    def elapsed_time(self):
        return round(self.__elapsed_time, 3)


    @property
    def test_time(self):
        return self.__test_time


    # ----------------------------------------------------------------------------------------------------------------

    def __str__(self, *args, **kwargs):
        return (f'SpeedRun:{{scale:{self.scale}, distance:{self.distance}, heading:{self.heading}, '
                f'throttle:{self.throttle}, average_reported_speed:{self.average_reported_speed}, '
                f'average_world_kph_speed:{self.average_world_kph_speed}, elapsed_time:{self.elapsed_time}, '
                f'model_ms_speed:{self.model_ms_speed}, world_kph_speed:{self.world_kph_speed}, '
                f'world_mph_speed:{self.world_mph_speed}, test_time:{self.test_time}}}')
