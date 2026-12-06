"""
Created on 6 Dec 2026

@author: Bruno Beloff (bbeloff@me.com)

A persistable record of the location and velocity of an MPU
The position field indicates millimetres UP from centre of the block.

{
    "type": "MPUTelemetry",
    "mpu_label": "MPU1",
    "block_label": "BLK1",
    "position": 123,
    "speed": 37.5,
    "heading": "UP"
}
"""

from collections import OrderedDict
from typing import Any, Self

from mrcs_core.data.json import JSONable
from mrcs_core.data.scale import Conv
from mrcs_core.equipment.block.block_enums import BlockHeading


# --------------------------------------------------------------------------------------------------------------------

class MPUTelemetry(JSONable):
    """
    a persistable record of the location and velocity of an MPU
    """


    @classmethod
    def construct_from_jdict(cls, jdict) -> Self:
        type_name = jdict.get('type')

        if type_name != cls.type_name():
            raise TypeError(f'required type:{cls.type_name()} got:{type_name}')

        mpu_label = jdict.get('mpu_label')
        block_label = jdict.get('block_label')
        position = int(jdict.get('position'))
        speed = float(jdict.get('speed'))
        heading = BlockHeading[jdict.get('heading')]

        return cls(mpu_label, block_label, position, speed, heading)


    # ----------------------------------------------------------------------------------------------------------------

    def __init__(self, mpu_label: str, block_label: str, position: int, speed: float, heading: BlockHeading):
        self.__mpu_label = mpu_label
        self.__block_label = block_label
        self.__position = position  # millimetres UP from centre of the block
        self.__speed = speed  # Kilometres per hour
        self.__heading = heading


    def __eq__(self, other: Any) -> bool:
        try:
            return (self.mpu_label == other.mpu_label and self.block_label == other.block_label and
                    self.position == other.position and self.speed == other.speed and self.heading == other.heading)
        except (AttributeError, TypeError):
            return False


    def __lt__(self, other: Any) -> bool:
        return self.mpu_label < other.mpu_label


    # ----------------------------------------------------------------------------------------------------------------

    def update(self, block_label: str, position: int, ms_speed: float, heading: BlockHeading) -> None:
        self.__block_label = block_label
        self.__position = position
        self.__speed = Conv.kph(ms_speed)
        self.__heading = heading


    # ----------------------------------------------------------------------------------------------------------------

    def as_json(self, **kwargs):
        jdict = OrderedDict()

        jdict['type'] = self.type_name()

        jdict['mpu_label'] = self.mpu_label
        jdict['block_label'] = self.block_label
        jdict['position'] = self.position
        jdict['speed'] = self.speed
        jdict['heading'] = self.heading

        return jdict


    # ----------------------------------------------------------------------------------------------------------------

    @property
    def mpu_label(self):
        return self.__mpu_label


    @property
    def block_label(self):
        return self.__block_label


    @property
    def position(self):
        return self.__position


    @property
    def speed(self):
        return self.__speed


    @property
    def heading(self):
        return self.__heading


    # ----------------------------------------------------------------------------------------------------------------

    def __str__(self, *args, **kwargs):
        return (f'MPUTelemetry:{{mpu_label:{self.mpu_label}, block_label:{self.block_label}, '
                f'position:{self.position}, speed:{self.speed}, heading:{self.heading}}}')
