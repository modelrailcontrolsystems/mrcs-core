"""
Created on 4 Jul 2026

@author: Bruno Beloff (bbeloff@me.com)

A DCC motive power unit (MPU) state
The label of the MPUStatus is found from the MPU Inventory

{
    "type": "MPUStatus",
    "label": "EMR Class 08",
    "addr": 3,
    "functions": "+-+",
    "throttle": 12,
    "reported_speed": 7,
    "world_kph_speed": 13.6,
    "direction": true,
    "rec": 1234.567
}
"""

from collections import OrderedDict
from typing import Any, Self

from mrcs_core.data.json import JSONable
from mrcs_core.equipment.motive_power_unit.mpu_functions import MPUFunctions
from mrcs_core.navigation.navigation import Direction


# --------------------------------------------------------------------------------------------------------------------

class MPUStatus(JSONable):
    """
    A DCC motive power unit (MPU) state
    """


    @classmethod
    def construct_from_jdict(cls, jdict) -> Self:
        try:
            label = jdict.get('label')
            mpu_address = int(jdict.get('addr'))
            functions = MPUFunctions.construct_from_jdict(jdict.get('functions'))
            throttle = jdict.get('throttle')
            reported_speed = jdict.get('reported_speed')
            world_kph_speed = jdict.get('world_kph_speed')
            direction = Direction[jdict.get('direction')]
            rec_time = float(jdict.get('rec'))

        except (TypeError, ValueError):
            raise ValueError(jdict)

        return cls(label, mpu_address, functions, throttle, reported_speed, world_kph_speed, direction, rec_time)


    # ----------------------------------------------------------------------------------------------------------------

    def __init__(self, label: str, mpu_address: int, functions: MPUFunctions, throttle: int,
                 reported_speed: int, world_kph_speed: float, direction: Direction, rec_time: float):
        self._label = label
        self._mpu_address = mpu_address
        self._functions = functions
        self._throttle = throttle
        self._reported_speed = reported_speed  # MPU decoder speed units
        self._world_kph_speed = world_kph_speed  # Kph
        self._direction = direction
        self.__rec_time = round(rec_time, 3)


    def __eq__(self, other: Any):
        try:
            return (self.label == other.label and self.mpu_address == other.mpu_address and
                    self.functions == other.functions and self.throttle == other.throttle and
                    self.reported_speed == other.reported_speed and self.world_kph_speed == other.world_kph_speed and
                    self.direction == other.direction)
        except (AttributeError, TypeError):
            return False


    def __lt__(self, other: Any):
        return self.label < other.label


    # ----------------------------------------------------------------------------------------------------------------

    def as_json(self, **kwargs):
        jdict = OrderedDict()

        jdict['type'] = self.type_name()

        jdict['label'] = self.label
        jdict['addr'] = self.mpu_address
        jdict['functions'] = self.functions
        jdict['throttle'] = self.throttle
        jdict['reported_speed'] = self.reported_speed

        if self.world_kph_speed is not None:
            jdict['world_kph_speed'] = self.world_kph_speed

        jdict['direction'] = self.direction
        jdict['rec'] = self.rec_time

        return jdict


    # ----------------------------------------------------------------------------------------------------------------

    @property
    def label(self):
        return self._label


    @property
    def mpu_address(self):
        return self._mpu_address


    @property
    def functions(self):
        return self._functions


    @property
    def throttle(self):
        return self._throttle


    @property
    def reported_speed(self):
        return self._reported_speed


    @property
    def world_kph_speed(self):
        return self._world_kph_speed


    @property
    def direction(self):
        return self._direction


    @property
    def rec_time(self):
        return self.__rec_time


    @rec_time.setter
    def rec_time(self, rec_time):
        self.__rec_time = round(rec_time, 3)


    # ----------------------------------------------------------------------------------------------------------------

    def __str__(self, *args, **kwargs):
        return (f'{self.__class__.__name__}:{{label:{self.label}, mpu_address:{self.mpu_address}, '
                f'functions:{self.functions.as_json()}, throttle:{self.throttle}, '
                f'reported_speed:{self.reported_speed}, world_kph_speed:{self.world_kph_speed}, '
                f'direction:{self.direction}, rec_time:{self.rec_time}}}')
