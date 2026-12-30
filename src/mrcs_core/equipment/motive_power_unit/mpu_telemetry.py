"""
Created on 6 Dec 2026

@author: Bruno Beloff (bbeloff@me.com)

A persistable record of the location and velocity of an MPU
The block_offset field indicates metres UP from DOWN-most end of block (model scale).

{
    "type": "MPUTelemetry",
    "mpu_label": "MPU1",
    "block_label": "BLK1",
    "block_offset": 123,
    "world_kph_speed": 37.5,
    "heading": "UP"
}
"""

from collections import OrderedDict
from typing import Any, Self

from mrcs_core.data.json import JSONable
from mrcs_core.navigation.navigation import Heading


# TODO: add "requires_calibration" boolean field - or block_offset None?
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
        block_offset = float(jdict.get('block_offset'))
        world_kph_speed = float(jdict.get('world_kph_speed'))
        heading = Heading[jdict.get('heading')]

        return cls(mpu_label, block_label, block_offset, world_kph_speed, heading)


    # ----------------------------------------------------------------------------------------------------------------

    def __init__(self, mpu_label: str, block_label: str, block_offset: float, world_kph_speed: float, heading: Heading):
        self.__mpu_label = mpu_label
        self.__block_label = block_label
        self.__block_offset = block_offset  # metres UP from DOWN-most end of block (model scale)
        self.__world_kph_speed = world_kph_speed  # Kph
        self.__heading = heading


    def __eq__(self, other: Any) -> bool:
        try:
            return (self.mpu_label == other.mpu_label and self.block_label == other.block_label and
                    self.block_offset == other.block_offset and self.world_kph_speed == other.world_kph_speed and
                    self.heading == other.heading)
        except (AttributeError, TypeError):
            return False


    def __lt__(self, other: Any) -> bool:
        return self.mpu_label < other.mpu_label


    # ----------------------------------------------------------------------------------------------------------------

    def update(self, block_label: str, block_offset: float, world_kph_speed: float, heading: Heading) -> None:
        self.__block_label = block_label
        self.__block_offset = block_offset
        self.__world_kph_speed = world_kph_speed
        self.__heading = heading


    # ----------------------------------------------------------------------------------------------------------------

    def as_json(self, **kwargs):
        jdict = OrderedDict()

        jdict['type'] = self.type_name()

        jdict['mpu_label'] = self.mpu_label
        jdict['block_label'] = self.block_label
        jdict['block_offset'] = self.block_offset
        jdict['world_kph_speed'] = self.world_kph_speed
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
    def block_offset(self):
        return self.__block_offset


    @property
    def world_kph_speed(self):
        return self.__world_kph_speed


    @property
    def heading(self):
        return self.__heading


    # ----------------------------------------------------------------------------------------------------------------

    def __str__(self, *args, **kwargs):
        return (f'{self.__class__.__name__}:{{mpu_label:{self.mpu_label}, block_label:{self.block_label}, '
                f'block_offset:{self.block_offset}, world_kph_speed:{self.world_kph_speed}, heading:{self.heading}}}')
