"""
Created on 25 Oct 2026

@author: Bruno Beloff (bbeloff@me.com)

The summary record of a single run along a track block

{
    "start": "2026-10-25T08:55:38.234+00:00",
    "distance": 500,
    "set": 5,
    "ars": 12.1,
    "elapsed": 17.123
}
"""

from collections import OrderedDict
from typing import Any, Self

from mrcs_core.data.iso_datetime import ISODatetime
from mrcs_core.data.json import JSONable
from mrcs_core.data.scale import Scale
from mrcs_core.equipment.block.block_enums import BlockHeading
from mrcs_core.operations.speed.speed_log import SpeedLog


# --------------------------------------------------------------------------------------------------------------------

class SpeedRun(JSONable):
    """
    The summary record of a single run along a track block
    """


    @classmethod
    def construct(cls, scale: Scale, distance: int, direction: BlockHeading, throttle: int, log: SpeedLog) -> Self:
        time = ISODatetime.now()

        return cls(scale, distance, direction, throttle, log.average_reported_speed, log.average_actual_speed,
                   log.total_elapsed_time, time)


    @classmethod
    def construct_from_jdict(cls, jdict) -> Self:
        scale = Scale[jdict.get('scale')]  # may raise KeyError

        distance = int(jdict.get('distance'))
        direction = BlockHeading[jdict.get('direction')]
        throttle = int(jdict.get('throttle'))
        average_reported_speed = float(jdict.get('ars'))
        average_actual_speed = None if jdict.get('aas') is None else float(jdict.get('aas'))
        elapsed_time = jdict.get('elapsed')

        test_time = ISODatetime.construct_from_jdict(jdict.get('test_time'))

        return cls(scale, distance, direction, throttle, average_reported_speed, average_actual_speed,
                   elapsed_time, test_time)


    # ----------------------------------------------------------------------------------------------------------------

    def __init__(self, scale: Scale, distance: int, direction: BlockHeading, throttle: int,
                 average_reported_speed: float, average_actual_speed: float | None,
                 elapsed_time: float, test_time: ISODatetime):
        self.__scale = scale
        self.__distance = distance  # mm
        self.__direction = direction
        self.__throttle = throttle  # MPU configuration speed units
        self.__average_reported_speed = average_reported_speed  # MPU decoder speed units
        self.__average_actual_speed = average_actual_speed  # Kph
        self.__elapsed_time = elapsed_time  # seconds
        self.__test_time = test_time  # ISO datetime


    def __eq__(self, other: Any):
        try:
            return (
                    self.scale == other.scale and self.distance == other.distance and
                    self.direction == other.direction and self.throttle == other.throttle and
                    self.average_reported_speed == other.average_reported_speed and
                    self.average_actual_speed == other.average_actual_speed and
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
        jdict['direction'] = self.direction
        jdict['throttle'] = self.throttle
        jdict['ars'] = self.average_reported_speed
        jdict['aas'] = self.average_actual_speed
        jdict['elapsed'] = self.elapsed_time

        jdict['model_ms_speed'] = self.model_ms_speed
        jdict['real_kph_speed'] = self.real_kph_speed
        jdict['real_mph_speed'] = self.real_mph_speed

        jdict['test_time'] = self.test_time

        return jdict


    # ----------------------------------------------------------------------------------------------------------------

    @property
    def model_ms_speed(self) -> float:
        return round((self.distance / 1000) / self.elapsed_time, 3)  # metres per second


    @property
    def real_kph_speed(self) -> float:
        return self.scale.kph(self.model_ms_speed)


    @property
    def real_mph_speed(self) -> float:
        return self.scale.mph(self.model_ms_speed)


    # ----------------------------------------------------------------------------------------------------------------

    @property
    def scale(self):
        return self.__scale


    @property
    def distance(self):
        return self.__distance


    @property
    def direction(self):
        return self.__direction


    @property
    def throttle(self):
        return self.__throttle


    @property
    def average_reported_speed(self):
        return round(self.__average_reported_speed, 3)


    @property
    def average_actual_speed(self):
        return None if self.__average_actual_speed is None else round(self.__average_actual_speed, 3)


    @property
    def elapsed_time(self):
        return round(self.__elapsed_time, 3)


    @property
    def test_time(self):
        return self.__test_time


    # ----------------------------------------------------------------------------------------------------------------

    def __str__(self, *args, **kwargs):
        return (f'SpeedRun:{{scale:{self.scale}, distance:{self.distance}, direction:{self.direction}, '
                f'throttle:{self.throttle}, average_reported_speed:{self.average_reported_speed}, '
                f'average_actual_speed:{self.average_actual_speed}, elapsed_time:{self.elapsed_time}, '
                f'model_ms_speed:{self.model_ms_speed}, real_kph_speed:{self.real_kph_speed}, '
                f'real_mph_speed:{self.real_mph_speed}, test_time:{self.test_time}}}')
