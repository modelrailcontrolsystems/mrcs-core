"""
Created on 9 Dec 2026

@author: Bruno Beloff (bbeloff@me.com)

The terms of navigation.
If you know any two, you can compute the third.

* Orientation
An enumeration of all the possible MPU orientations
The orientation of an MPU is reported by the BlockOccupancyReport

* Direction
An enumeration of all the possible MPU directions
The MPU direction is reported by the MPUConfigurationReport.

* Heading
An enumeration of all the possible MPU and Block headings
The Heading may be determined by the route planner or from an MPU's direction and orientation.

Blocks should also be assigned a heading - this is necessary for correct signal operation.
"""

from enum import IntEnum, unique
from typing import Self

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

    def is_known(self) -> bool:
        return self in [Orientation.FORWARDS, Orientation.BACKWARDS]


    # ----------------------------------------------------------------------------------------------------------------

    def as_json(self, **kwargs):
        return self.name


    # ----------------------------------------------------------------------------------------------------------------

    def __str__(self, *args, **kwargs):
        return f'{self.name}{{0x{self.value:02x}}}'


# --------------------------------------------------------------------------------------------------------------------

@unique
class Direction(JSONable, IntEnum, metaclass=ABCMetaEnum):
    """
    an enumeration of all the possible MPU directions
    """

    FORWARD = 0
    REVERSE = 1
    UNKNOWN = 2


    @classmethod
    def for_orientation_heading(cls, orientation: Orientation, heading: Heading) -> Self:
        if not heading.is_assigned():
            raise ValueError(f'Cannot determine direction when heading is {heading.name}.')

        if orientation == Orientation.FORWARDS:
            return cls.FORWARD if heading == Heading.UP else cls.REVERSE

        if orientation == Orientation.BACKWARDS:
            return cls.REVERSE if heading == Heading.UP else cls.FORWARD

        raise ValueError(f'Cannot determine direction when orientation is {orientation.name}.')


    @classmethod
    def for_mpu_config(cls, reverse: bool) -> Self:
        return cls.REVERSE if reverse else cls.FORWARD


    # ----------------------------------------------------------------------------------------------------------------

    def is_known(self) -> bool:
        return self in [Direction.FORWARD, Direction.REVERSE]


    # ----------------------------------------------------------------------------------------------------------------

    def as_json(self, **kwargs):
        return self.name


    # ----------------------------------------------------------------------------------------------------------------

    def __str__(self, *args, **kwargs):
        return f'{self.name}{{{self.value}}}'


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


    @classmethod
    def for_orientation_direction(cls, orientation: Orientation, direction: Direction) -> Self:
        if not direction.is_known():
            raise ValueError(f'Cannot determine heading when direction is {direction.name}.')

        if orientation == Orientation.FORWARDS:
            return cls.UP if direction == Direction.FORWARD else cls.DOWN

        if orientation == Orientation.BACKWARDS:
            return cls.DOWN if direction == Direction.FORWARD else cls.UP

        raise ValueError(f'Cannot determine heading when orientation is {orientation.name}.')


    # ----------------------------------------------------------------------------------------------------------------

    def is_assigned(self) -> bool:
        return self in [Heading.UP, Heading.DOWN]


    # ----------------------------------------------------------------------------------------------------------------

    def as_prolog(self):
        return self.name.lower()


    def as_json(self, **kwargs):
        return self.name


    # ----------------------------------------------------------------------------------------------------------------

    def __str__(self, *args, **kwargs):
        return f'{self.name}{{{self.value}}}'
