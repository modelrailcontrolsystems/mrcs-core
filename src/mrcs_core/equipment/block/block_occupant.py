"""
Created on 16 Jun 2026

@author: Bruno Beloff (bbeloff@me.com)

An MPU occupant of a block

Classes in support of the Rocco Z21 DCC control router station:
https://www.z21.eu/en/products/z21

{
    "addr": 22136,
    "orientation": "BACKWARDS",
    "rec": 123456.789
}
"""

from collections import OrderedDict
from typing import Any

from mrcs_core.data.json import JSONable
from mrcs_core.navigation.navigation import Direction, Heading, Orientation


# --------------------------------------------------------------------------------------------------------------------

class BlockOccupant(JSONable):
    """
    An MPU occupant of a block
    """


    @classmethod
    def construct_from_jdict(cls, jdict) -> BlockOccupant:
        mpu_address = int(jdict.get('addr'))
        orientation = Orientation[jdict.get('orientation')]  # may raise KeyError
        rec_time = float(jdict.get('rec'))

        return cls(mpu_address, orientation, rec_time)


    # ----------------------------------------------------------------------------------------------------------------

    def __init__(self, mpu_address: int, orientation: Orientation, rec_time: float):
        self.__mpu_address = mpu_address
        self.__orientation = orientation
        self.__rec_time = round(rec_time, 3)


    def __eq__(self, other: Any):
        try:
            return (self.mpu_address == other.mpu_address and self.orientation == other.orientation and
                    self.rec_time == other.rec_time)
        except (AttributeError, TypeError):
            return False


    def __lt__(self, other: Any):
        return self.mpu_address < other.mpu_address


    # ----------------------------------------------------------------------------------------------------------------

    def has_mpu_address(self) -> bool:
        return self.mpu_address > 0


    def direction(self, heading: Heading) -> Direction:
        return Direction.for_orientation_heading(self.orientation, heading)


    # ----------------------------------------------------------------------------------------------------------------

    def as_json(self, **kwargs):
        jdict = OrderedDict()

        jdict['addr'] = self.mpu_address
        jdict['orientation'] = self.orientation
        jdict['rec'] = self.rec_time

        return jdict


    # ----------------------------------------------------------------------------------------------------------------

    @property
    def mpu_address(self):
        return self.__mpu_address


    @property
    def orientation(self):
        return self.__orientation


    @property
    def rec_time(self):
        return self.__rec_time


    @rec_time.setter
    def rec_time(self, rec_time):
        self.__rec_time = round(rec_time, 3)


    # ----------------------------------------------------------------------------------------------------------------

    def __str__(self, *args, **kwargs):
        return (f'{self.__class__.__name__}:{{mpu_address:{self.mpu_address}, orientation:{self.orientation.name}, '
                f'rec_time:{self.rec_time}}}')
