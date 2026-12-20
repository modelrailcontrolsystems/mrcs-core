"""
Created on 5 Nov 2026

@author: Bruno Beloff (bbeloff@me.com)

Conversion between model and real-world measurement units

By convention, model measurements are made in metres and metres per second, whereas measurements in kilometres, miles,
kilometres per hour and miles per hour relate to the real-world equivalents.
"""

from enum import IntEnum, unique

from mrcs_core.data.json import JSONable
from mrcs_core.data.meta_enum import ABCMetaEnum


# --------------------------------------------------------------------------------------------------------------------

class Conv(object):
    """
    conversion between model and real-world measurement units
    """

    METRES_TO_KILOMETRES = 0.001
    METRES_TO_MILES = 0.000621371


    @classmethod
    def ms(cls, kph: float) -> float:
        return round(kph / 3.6, 3)


    @classmethod
    def kph(cls, ms: float) -> float:
        return round(ms * 3.6, 3)


# --------------------------------------------------------------------------------------------------------------------


@unique
class Gauge(JSONable, IntEnum, metaclass=ABCMetaEnum):
    """
    supported model scales
    """

    O = 45
    OO = 76
    TT = 120
    N = 148


    # ----------------------------------------------------------------------------------------------------------------

    def world_kilometres(self, model_metres: float) -> float:
        return round(model_metres * Conv.METRES_TO_KILOMETRES * self.value, 1)


    def world_miles(self, model_metres: float) -> float:
        return round(model_metres * Conv.METRES_TO_MILES * self.value, 1)


    # ----------------------------------------------------------------------------------------------------------------

    def as_json(self, **kwargs):
        return self.name


    # ----------------------------------------------------------------------------------------------------------------

    def __str__(self, *args, **kwargs):
        return f'{self.name}{{{self.value}}}'


# --------------------------------------------------------------------------------------------------------------------


@unique
class Scale(JSONable, IntEnum, metaclass=ABCMetaEnum):
    """
    supported model scales
    """

    O = 45
    OO = 76
    HO = 87
    TT = 120
    N = 148


    # ----------------------------------------------------------------------------------------------------------------

    def model_ms_speed(self, world_kph_speed: float) -> float:
        return round(world_kph_speed / (Conv.METRES_TO_KILOMETRES * 60 * 60 * self.value), 3)


    def world_kph_speed(self, model_ms_speed: float) -> float:
        return round(model_ms_speed * Conv.METRES_TO_KILOMETRES * 60 * 60 * self.value, 1)


    def world_mph_speed(self, model_ms_speed: float) -> float:
        return round(model_ms_speed * Conv.METRES_TO_MILES * 60 * 60 * self.value, 1)


    # ----------------------------------------------------------------------------------------------------------------

    def as_json(self, **kwargs):
        return self.name


    # ----------------------------------------------------------------------------------------------------------------

    def __str__(self, *args, **kwargs):
        return f'{self.name}{{{self.value}}}'
