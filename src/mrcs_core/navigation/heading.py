"""
Created on 9 Dec 2026

@author: Bruno Beloff (bbeloff@me.com)

An enumeration of all the possible MPU and Block headings
The Heading may be determined by the route planner. It should also be possible to determine Heading from an MPU's
direction and orientation.
Blocks should be assigned a heading - this is necessary for correct signal operation.
"""

from enum import IntEnum, unique

from mrcs_core.data.json import JSONable
from mrcs_core.data.meta_enum import ABCMetaEnum


# --------------------------------------------------------------------------------------------------------------------

@unique
class Heading(JSONable, IntEnum, metaclass=ABCMetaEnum):
    """
    an enumeration of all the possible MPU and Block headings
    """

    UNASSIGNED = 0
    UP = 1
    DOWN = 2


    @classmethod
    def construct_from_prolog(cls, pname: str):
        return Heading[pname.upper()]


    # ----------------------------------------------------------------------------------------------------------------

    def is_valid(self) -> bool:
        return self in [Heading.UP, Heading.DOWN]


    # ----------------------------------------------------------------------------------------------------------------

    def as_json(self, **kwargs):
        return self.name


    # ----------------------------------------------------------------------------------------------------------------

    def __str__(self, *args, **kwargs):
        return f'{self.name}{{{self.value}}}'
