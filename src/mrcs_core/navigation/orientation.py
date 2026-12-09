"""
Created on 9 Dec 2026

@author: Bruno Beloff (bbeloff@me.com)

An enumeration of all the possible MPU orientations
The orientation is reported by the BlockOccupancyReport
"""

from enum import IntEnum, unique

from mrcs_core.data.json import JSONable
from mrcs_core.data.meta_enum import ABCMetaEnum


# --------------------------------------------------------------------------------------------------------------------

@unique
class Orientation(JSONable, IntEnum, metaclass=ABCMetaEnum):
    """
    an enumeration of all the possible MPU orientations
    """

    UNKNOWN = 0x00
    FORWARDS = 0x02
    BACKWARDS = 0x03


    # ----------------------------------------------------------------------------------------------------------------

    def as_json(self, **kwargs):
        return self.name


    # ----------------------------------------------------------------------------------------------------------------

    def __str__(self, *args, **kwargs):
        return f'{self.name}{{0x{self.value:02x}}}'
