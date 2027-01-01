"""
Created on 2 Jul 2026

@author: Bruno Beloff (bbeloff@me.com)

The current status of a block
The label of the BlockStatus is found from the Block Inventory, which maps BlockReport IDs to BlockStatus labels.

{
    "type": "BlockStatus",
    "label": "N01",
    "addr": "5/6",
    "heading": "UP",
    "voltage": "OCCUPIED_WITH_VOLTAGE",
    "occupants": [
        {
            "addr": 4660,
            "orientation": "FORWARDS",
            "rec": 123456.789
        },
        {
            "addr": 17767,
            "orientation": "FORWARDS",
            "rec": 123456.789
        }
    ]
}
"""

from collections import OrderedDict
from typing import Any, Self

from mrcs_core.data.json import JSONable
from mrcs_core.equipment.block.block_address import BlockAddress
from mrcs_core.equipment.block.block_enums import BlockVoltage
from mrcs_core.equipment.block.block_occupant import BlockOccupant
from mrcs_core.navigation.navigation import Heading


# --------------------------------------------------------------------------------------------------------------------

class BlockStatus(JSONable):
    """
    The current status of a block
    """


    # TODO: replace the containing_block function with one in Telemetry, which gives a unique Block

    @classmethod
    def containing_block(cls, blocks: list[BlockStatus], mpu_address: int) -> BlockStatus:
        for block in blocks:
            if block.contains_occupant(mpu_address):  # note that the MPU may be in more than one block
                return block

        raise KeyError(mpu_address)


    # ----------------------------------------------------------------------------------------------------------------

    @classmethod
    def construct_from_jdict(cls, jdict) -> Self:
        label = jdict.get('label')
        address = BlockAddress.construct_from_jdict(jdict.get('addr'))

        # may raise KeyError
        heading = Heading[jdict.get('heading')]

        # may raise KeyError
        voltage = BlockVoltage[jdict.get('voltage')]

        occupants = [BlockOccupant.construct_from_jdict(occupant_jdict) for occupant_jdict in
                     jdict.get('occupants', [])]

        return cls(label, address, heading, voltage, *occupants)


    # ----------------------------------------------------------------------------------------------------------------

    # TODO: occupants should be a dict keyed by mpu_address
    def __init__(self, label: str, address: BlockAddress, heading: Heading, voltage: BlockVoltage,
                 *occupants: BlockOccupant):
        self._label = label
        self._address = address
        self._heading = heading
        self._voltage = voltage
        self._occupants = occupants


    def __eq__(self, other: Any):
        try:
            return (
                    self.label == other.label and self.address == other.address and
                    self.heading == other.heading and self.voltage == other.voltage and
                    self.occupants == other.occupants)
        except (AttributeError, TypeError):
            return False


    def __lt__(self, other: Any):
        return self.label < other.label


    # ----------------------------------------------------------------------------------------------------------------

    def contains_occupant(self, mpu_address: int) -> bool:
        for occupant in self.occupants:
            if occupant.mpu_address == mpu_address:
                return True

        return False


    def occupant(self, mpu_address: int) -> BlockOccupant:
        for occupant in self._occupants:
            if occupant.mpu_address == mpu_address:
                return occupant

        raise KeyError(mpu_address)


    # ----------------------------------------------------------------------------------------------------------------

    def as_json(self, **kwargs):
        jdict = OrderedDict()

        jdict['type'] = self.type_name()

        jdict['label'] = self.label
        jdict['addr'] = self.address
        jdict['heading'] = self.heading
        jdict['voltage'] = self.voltage
        jdict['occupants'] = self.occupants

        return jdict


    # ----------------------------------------------------------------------------------------------------------------

    @property
    def label(self):
        return self._label


    @property
    def address(self):
        return self._address


    @property
    def heading(self):
        return self._heading


    @property
    def voltage(self):
        return self._voltage


    @property
    def occupants(self):
        return sorted(self._occupants)


    # ----------------------------------------------------------------------------------------------------------------

    def __str__(self, *args, **kwargs):
        occupants = '[' + ', '.join(map(str, self.occupants)) + ']'
        return (f'BlockStatus:{{label:{self.label}, address:{self.address}, heading:{self.heading.name}, '
                f'voltage:{self.voltage.name}, occupants:{occupants}}}')
