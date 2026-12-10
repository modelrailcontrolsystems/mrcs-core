"""
Created on 6 Jun 2026

@author: Bruno Beloff (bbeloff@me.com)

A motive power unit (MPU) configuration

{
    "type": "MPUConfigurationReport",
    "addr": 3,
    "functions": "+-+",
    "busy": false,
    "stepping": "STEPS_28",
    "speed": 12,
    "reverse": true,
    "consist": false,
    "smart_search": true
}
"""

from collections import OrderedDict
from typing import Any

from mrcs_core.data.json import JSONable
from mrcs_core.equipment.motive_power_unit.mpu_enums import ThrottleSteps
from mrcs_core.equipment.motive_power_unit.mpu_functions import MPUFunctions
from mrcs_core.navigation.navigation import Direction


# --------------------------------------------------------------------------------------------------------------------

class MPUConfigurationReport(JSONable):
    """
    A motive power unit (MPU) configuration
    """


    @classmethod
    def construct_from_jdict(cls, jdict) -> MPUConfigurationReport:
        type_name = jdict.get('type')

        if type_name != cls.type_name():
            raise TypeError(f'required type:{cls.type_name()} got:{type_name}')

        mpu_address = int(jdict.get('addr'))
        functions = MPUFunctions.construct_from_jdict(jdict.get('functions'))
        is_busy = jdict.get('busy')
        stepping = ThrottleSteps[jdict.get('stepping')]
        throttle = jdict.get('throttle')
        reverse = jdict.get('reverse')
        double_traction = jdict.get('consist')
        smart_search = jdict.get('smart_search')

        return cls(mpu_address, functions, is_busy, stepping, throttle, reverse, double_traction, smart_search)


    # ----------------------------------------------------------------------------------------------------------------

    def __init__(self, mpu_address: int, functions: MPUFunctions, is_busy: bool, stepping: ThrottleSteps,
                 throttle: int, reverse: bool, double_traction: bool, smart_search: bool):
        self._mpu_address = mpu_address
        self._functions = functions
        self._is_busy = is_busy
        self._stepping = stepping
        self._throttle = throttle
        self._reverse = reverse
        self._double_traction = double_traction
        self._smart_search = smart_search


    def __eq__(self, other: Any):
        try:
            return (self.mpu_address == other.mpu_address and self.functions == other.functions and
                    self.is_busy == other.is_busy and self.stepping == other.stepping and
                    self.throttle == other.throttle and self.reverse == other.reverse and
                    self.double_traction == other.double_traction and self.smart_search == other.smart_search)
        except (AttributeError, TypeError):
            return False


    def __lt__(self, other: Any):
        return self.mpu_address < other.mpu_address


    # ----------------------------------------------------------------------------------------------------------------

    def as_json(self, **kwargs):
        jdict = OrderedDict()

        jdict['type'] = self.type_name()

        jdict['addr'] = self.mpu_address
        jdict['functions'] = self.functions
        jdict['busy'] = self.is_busy
        jdict['stepping'] = self.stepping
        jdict['throttle'] = self.throttle
        jdict['reverse'] = self.reverse
        jdict['consist'] = self.double_traction
        jdict['smart_search'] = self.smart_search

        return jdict


    # ----------------------------------------------------------------------------------------------------------------

    @property
    def is_emergency_stop(self) -> bool:
        return self.throttle == 1


    @property
    def direction(self) -> Direction:
        return Direction.for_mpu_config(self.reverse)


    # ----------------------------------------------------------------------------------------------------------------

    @property
    def mpu_address(self):
        return self._mpu_address


    @property
    def functions(self):
        return self._functions


    @property
    def is_busy(self):
        return self._is_busy


    @property
    def stepping(self):
        return self._stepping


    @property
    def throttle(self):
        return self._throttle


    @property
    def reverse(self):
        return self._reverse


    @property
    def double_traction(self):
        return self._double_traction


    @property
    def smart_search(self):
        return self._smart_search


    # ----------------------------------------------------------------------------------------------------------------

    def __str__(self, *args, **kwargs):
        return (f'{self.__class__.__name__}:{{mpu_address:{self.mpu_address}, functions:{self.functions.as_json()}, '
                f'is_busy:{self.is_busy}, stepping:{self.stepping}, throttle:{self.throttle}, '
                f'reverse:{self.reverse}, double_traction:{self.double_traction}, smart_search:{self.smart_search}}}')
