"""
Created on 9 Dec 2026

@author: Bruno Beloff (bbeloff@me.com)

An enumeration of all the possible MPU directions
The MPU direction is reported by the MPUConfigurationReport.
"""

from enum import IntEnum, unique
from typing import Self

from mrcs_core.data.json import JSONable
from mrcs_core.data.meta_enum import ABCMetaEnum
from mrcs_core.navigation.heading import Heading
from mrcs_core.navigation.orientation import Orientation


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
    def for_occupant_heading(cls, orientation: Orientation, heading: Heading) -> Self:
        if not heading.is_valid():
            raise ValueError(f'Cannot determine MPUDirection when heading is {heading.name}.')

        if orientation == Orientation.FORWARDS:
            return cls.FORWARD if heading == Heading.UP else cls.REVERSE

        if orientation == Orientation.BACKWARDS:
            return cls.REVERSE if heading == Heading.UP else cls.FORWARD

        raise ValueError(f'Cannot determine MPUDirection when orientation is {orientation.name}.')


    @classmethod
    def for_mpu_config(cls, reverse: bool) -> Self:
        return cls.REVERSE if reverse else cls.FORWARD


    # ----------------------------------------------------------------------------------------------------------------

    def as_json(self, **kwargs):
        return self.name


    # ----------------------------------------------------------------------------------------------------------------

    def __str__(self, *args, **kwargs):
        return f'{self.name}{{{self.value}}}'
