"""
Created on 6 Jun 2026

@author: Bruno Beloff (bbeloff@me.com)

Block occupany detector reports

Notes:

* If an MPU enters a block that is also occupied by another MPU which straddles the further block, then the detectors
will incorrectly locate the MPU in the further block too. Thus, navigation must be based only on entry into the
anticipated block and not on the - potentially incorrectly - reported blocks.

* A Z21 rule is that the last occupant in a BlockOccupancyReport must be empty. For example, if there
are two MPUs in a BlockOccupancyReport, then a further BlockOccupancyReport is sent, containing no occupants. We call
this report the "empty tail", such a report should be ignored by an occupancy monitor.


Based on the Roco 10808 detector:
https://www.roco.cc/ren/products/control/accessories/10808-z21-detector.html


Based on code:
https://github.com/botmonster/z21aio/tree/main
"""

from abc import ABC
from collections import OrderedDict
from typing import Any

from mrcs_core.data.json import JSONable
from mrcs_core.equipment.block.block_enums import BlockVoltage
from mrcs_core.equipment.block.block_id import BlockID
from mrcs_core.equipment.block.block_occupant import BlockOccupant


# --------------------------------------------------------------------------------------------------------------------

class BlockReport(JSONable, ABC):
    """
    An abstract block report
    """


    @classmethod
    def construct_from_jdict(cls, jdict) -> BlockVoltageReport | BlockOccupancyReport:
        type_name = jdict.get('type')

        if type_name == 'BlockVoltageReport':
            return BlockVoltageReport.construct_from_jdict(jdict)

        if type_name == 'BlockOccupancyReport':
            return BlockOccupancyReport.construct_from_jdict(jdict)

        raise TypeError(f'unsupported type:{type_name}')


    # ----------------------------------------------------------------------------------------------------------------

    def __init__(self, block_id: BlockID):
        self._block_id = block_id


    def __lt__(self, other: Any):
        return self.block_id < other.block_id


    # ----------------------------------------------------------------------------------------------------------------

    @property
    def address(self):
        return self.block_id.address


    # ----------------------------------------------------------------------------------------------------------------

    @property
    def block_id(self):
        return self._block_id


# --------------------------------------------------------------------------------------------------------------------

class BlockVoltageReport(BlockReport):
    """
    A block report, including voltage
    """


    @classmethod
    def construct_from_jdict(cls, jdict) -> BlockVoltageReport:
        type_name = jdict.get('type')

        if type_name != cls.type_name():
            raise TypeError(f'required type:{cls.type_name()} got:{type_name}')

        block_id = BlockID.construct_from_jdict(jdict.get('id'))

        if block_id is None:
            raise ValueError(f'missing BlockID in:{jdict}')

        voltage = BlockVoltage[jdict.get('voltage')]  # may raise KeyError
        rec_time = float(jdict.get('rec'))

        return cls(block_id, voltage, rec_time)


    # ----------------------------------------------------------------------------------------------------------------

    def __init__(self, block_id: BlockID, voltage: BlockVoltage, rec_time: float):
        super().__init__(block_id)

        self.__voltage = voltage
        self.__rec_time = round(rec_time, 3)


    def __eq__(self, other: Any):
        try:
            return (self.block_id == other.block_id and self.voltage == other.voltage and
                    self.rec_time == other.rec_time)
        except (AttributeError, TypeError):
            return False


    # ----------------------------------------------------------------------------------------------------------------

    def as_json(self, **kwargs):
        jdict = OrderedDict()

        jdict['type'] = self.type_name()

        jdict['id'] = self.block_id
        jdict['voltage'] = self.voltage
        jdict['rec'] = self.rec_time

        return jdict


    # ----------------------------------------------------------------------------------------------------------------

    @property
    def voltage(self):
        return self.__voltage


    @property
    def rec_time(self):
        return self.__rec_time


    @rec_time.setter
    def rec_time(self, rec_time):
        self.__rec_time = round(rec_time, 3)


    # ----------------------------------------------------------------------------------------------------------------

    def __str__(self, *args, **kwargs):
        return (f'{self.__class__.__name__}:{{block_id:{self.block_id}, voltage:{self.voltage.name}, '
                f'rec_time:{self.rec_time}}}')


# --------------------------------------------------------------------------------------------------------------------

class BlockOccupancyReport(BlockReport):
    """
    A block report, including occupancy
    """


    @classmethod
    def construct_from_jdict(cls, jdict) -> BlockOccupancyReport:
        type_name = jdict.get('type')

        if type_name != cls.type_name():
            raise TypeError(f'required type:{cls.type_name()} got:{type_name}')

        block_id = BlockID.construct_from_jdict(jdict.get('id'))

        if block_id is None:
            raise ValueError(f'missing BlockID in:{jdict}')

        occupant_group = jdict.get('group')
        occupants = [BlockOccupant.construct_from_jdict(occupant) for occupant in jdict.get('occupants', [])]

        return cls(block_id, occupant_group, occupants)


    # ----------------------------------------------------------------------------------------------------------------

    def __init__(self, block_id: BlockID, occupant_group: int, occupants: list[BlockOccupant]):
        super().__init__(block_id)

        self.__occupant_group = occupant_group
        self.__occupants = occupants


    def __eq__(self, other: Any):
        try:
            return (self.block_id == other.block_id and
                    self.occupant_group == other.occupant_group and self.occupants == other.occupants)
        except (AttributeError, TypeError):
            return False


    # ----------------------------------------------------------------------------------------------------------------

    def as_json(self, **kwargs):
        jdict = OrderedDict()

        jdict['type'] = self.type_name()

        jdict['id'] = self.block_id
        jdict['group'] = self.occupant_group
        jdict['occupants'] = self.occupants

        return jdict


    # ----------------------------------------------------------------------------------------------------------------

    @property
    def has_occupants(self):
        return bool(len(self.occupants))


    @property
    def is_empty_tail(self) -> bool:
        return self.occupant_group > 1 and not self.has_occupants


    @property
    def is_final_group(self) -> bool:
        """
        a group of two occupants is always followed by another group - any other group completes the occupants
        """
        return len(self.occupants) < 2


    # ----------------------------------------------------------------------------------------------------------------

    @property
    def occupant_group(self):
        return self.__occupant_group


    @property
    def occupants(self):
        return self.__occupants


    # ----------------------------------------------------------------------------------------------------------------

    def __str__(self, *args, **kwargs):
        occupants = '[' + ', '.join(map(str, self.occupants)) + ']'

        return (f'{self.__class__.__name__}:{{block_id:{self.block_id}, '
                f'occupant_group:{self.occupant_group}, occupants:{occupants}}}')
