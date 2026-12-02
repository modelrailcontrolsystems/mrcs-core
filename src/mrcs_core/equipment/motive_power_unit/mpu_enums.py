"""
Created on 6 Jun 2026

@author: Bruno Beloff (bbeloff@me.com)

The enumerated types used by MPU equipment

Classes in support of the Rocco Z21 DCC control router station:
https://www.z21.eu/en/products/z21

Based on code:
https://github.com/botmonster/z21aio/tree/main
https://gitlab.com/z21-fpm/z21_python
"""

from enum import IntEnum, unique
from typing import Self

from mrcs_core.data.json import JSONable
from mrcs_core.data.meta_enum import ABCMetaEnum
from mrcs_core.equipment.block.block_enums import BlockHeading, BlockOccupantOrientation


# --------------------------------------------------------------------------------------------------------------------

@unique
class MPUDirection(JSONable, IntEnum, metaclass=ABCMetaEnum):
    """
    An enumeration of all the possible MPU directions
    """

    FORWARD = 0
    REVERSE = 1
    UNKNOWN = 2


    @classmethod
    def for_occupant_heading(cls, orientation: BlockOccupantOrientation, heading: BlockHeading) -> Self:
        if heading not in [BlockHeading.UP, BlockHeading.DOWN]:
            raise ValueError(f'Cannot determine MPUDirection when heading is {heading.name}.')

        if orientation == BlockOccupantOrientation.FORWARDS:
            return cls.FORWARD if heading == BlockHeading.UP else cls.REVERSE

        if orientation == BlockOccupantOrientation.BACKWARDS:
            return cls.REVERSE if heading == BlockHeading.UP else cls.FORWARD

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


# --------------------------------------------------------------------------------------------------------------------

@unique
class ThrottleSteps(JSONable, IntEnum, metaclass=ABCMetaEnum):
    """
    An enumeration of all the possible DCC throttle step resolutions
    """

    STEPS_14 = 0
    STEPS_28 = 2
    STEPS_128 = 4


    # ----------------------------------------------------------------------------------------------------------------

    def to_speed_byte(self) -> int:
        """Convert to speed command byte prefix."""
        match self:
            case self.STEPS_14:
                return 0x10
            case self.STEPS_28:
                return 0x12
            case self.STEPS_128:
                return 0x13


    @property
    def max_speed(self) -> int:
        """Maximum speed value for this throttle mode."""
        match self:
            case self.STEPS_14:
                return 14
            case self.STEPS_28:
                return 28
            case self.STEPS_128:
                return 128


    # ----------------------------------------------------------------------------------------------------------------

    def as_json(self, **kwargs):
        return self.name


    # ----------------------------------------------------------------------------------------------------------------

    def __str__(self, *args, **kwargs):
        return f'{self.name}{{{self.value}}}'
