"""
Created on 16 Jun 2026

@author: Bruno Beloff (bbeloff@me.com)

An MPU occupant of a block

Classes in support of the Rocco Z21 DCC control router station:
https://www.z21.eu/en/products/z21
"""

from collections import OrderedDict
from typing import Any

from mrcs_core.data.json import JSONable
from mrcs_core.equipment.block.block_enums import BlockHeading, BlockOccupantFacing
from mrcs_core.equipment.motive_power_unit.mpu_enums import MPUDirection


# --------------------------------------------------------------------------------------------------------------------

class BlockOccupant(JSONable):
    """
    An MPU occupant of a block
    """


    @classmethod
    def construct_from_jdict(cls, jdict) -> BlockOccupant:
        mpu_address = int(jdict.get('addr'))

        # may raise KeyError
        facing = BlockOccupantFacing[jdict.get('facing')]

        return cls(mpu_address, facing)


    # ----------------------------------------------------------------------------------------------------------------

    def __init__(self, mpu_address: int, facing: BlockOccupantFacing):  # , is_valid: bool
        self._mpu_address = mpu_address
        self._facing = facing
        # self._is_valid = is_valid


    def __eq__(self, other: Any):
        try:
            return self.mpu_address == other.mpu_address and self.facing == other.facing
        except (AttributeError, TypeError):
            return False


    def __lt__(self, other: Any):
        return self.mpu_address < other.mpu_address


    # ----------------------------------------------------------------------------------------------------------------

    def has_mpu_address(self) -> bool:
        return self.mpu_address > 0


    def direction(self, heading: BlockHeading) -> MPUDirection:
        return MPUDirection.for_occupant_heading(self.facing, heading)


    # ----------------------------------------------------------------------------------------------------------------

    def as_json(self, **kwargs):
        jdict = OrderedDict()

        jdict['addr'] = self.mpu_address
        jdict['facing'] = self.facing

        return jdict


    # ----------------------------------------------------------------------------------------------------------------

    @property
    def mpu_address(self):
        return self._mpu_address


    @property
    def facing(self):
        return self._facing


    # ----------------------------------------------------------------------------------------------------------------

    def __str__(self, *args, **kwargs):
        return f'BlockOccupant:{{mpu_address:{self.mpu_address}, facing:{self.facing.name}}}'
