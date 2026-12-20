"""
Created on 16 Oct 2026

@author: Bruno Beloff (bbeloff@me.com)

Equipment identifiers

https://docs.python.org/3/howto/enum.html
"""

from enum import IntEnum, StrEnum, unique
from typing import Any

from mrcs_core.data.meta_enum import MetaEnum


# --------------------------------------------------------------------------------------------------------------------

@unique
class EquipmentType(StrEnum, metaclass=MetaEnum):
    """
    An enumeration of all the possible equipment types
    """

    ALR = 'ALR'  # infrastructure: alert broadcaster
    API = 'API'  # infrastructure: MRCS Web API
    CLK = 'CLK'  # infrastructure: clock: cron, crontab, etc.
    CRT = 'CRT'  # infrastructure: control router
    REC = 'REC'  # infrastructure: message recorder
    CLU = 'CLU'  # infrastructure: command-line utility
    TST = 'TST'  # infrastructure: test equipment

    DCP = 'DCP'  # operations: decoupler
    LGP = 'LGP'  # operations: lighting group
    LVL = 'LVL'  # operations: level crossing
    MPU = 'MPU'  # operations: motive power unit
    SCH = 'SCH'  # operations: schedule controller
    SIG = 'SIG'  # operations: signal
    SPD = 'SPD'  # operations: speed trial manager
    TEL = 'TEL'  # operations: motive power unit telemetry
    TRK = 'TRK'  # operations: track: block, track, turnout
    TRS = 'TRS'  # operations: train set (may be multi-headed)

    BOS = 'BOS'  # sensor: block occupancy detector
    LID = 'LID'  # sensor: LiDAR
    VIS = 'VIS'  # sensor: vision


    def __lt__(self, other: Any):
        return self.value < other.value


# --------------------------------------------------------------------------------------------------------------------

@unique
class CLU(IntEnum, metaclass=MetaEnum):
    """
    An enumeration of all the command-line utility (CLU) serial numbers
    """

    ALERT = 1  # infrastructure: mrcs_control_subscriber CLU
    COMMANDER = 2  # infrastructure: mrcs_control_command CLU
    INVENTORY_MANAGER = 3  # infrastructure: mrcs_control_inventory CLU
    LAYOUT_MANAGER = 4  # infrastructure: mrcs_control_layout CLU
    SUBSCRIBER = 5  # infrastructure: mrcs_control_subscriber CLU
    TELEMETRY = 6  # infrastructure: mrcs_control_telemetry_client CLU


    # ----------------------------------------------------------------------------------------------------------------

    def __str__(self, *args, **kwargs):
        return f'{self.name}{{{self.value}}}'


# --------------------------------------------------------------------------------------------------------------------

@unique
class CLK(IntEnum, metaclass=MetaEnum):
    """
    An enumeration of all the clock (CLK) serial numbers
    """

    CRON = 1  # infrastructure: CronNode
    CRONTAB = 2  # infrastructure: CrontabNode
    CLOCK_CONF = 3  # infrastructure: ClockConfNode
    CLOCK_MANAGER = 4  # infrastructure: ClockManagerNode


    # ----------------------------------------------------------------------------------------------------------------

    def __str__(self, *args, **kwargs):
        return f'{self.name}{{{self.value}}}'


# --------------------------------------------------------------------------------------------------------------------

@unique
class CRT(IntEnum, metaclass=MetaEnum):
    """
    An enumeration of all the control router (CRT) serial numbers, each associated with different data topics
    """

    ROUTER = 1

    UNCLASSIFIED = 2
    COMMON = 3

    SYSTEM = 4
    TRACK = 5
    TURNOUT = 6
    BLOCK = 7
    SIGNAL = 8
    MPU = 9


    # ----------------------------------------------------------------------------------------------------------------

    def __str__(self, *args, **kwargs):
        return f'{self.name}{{{self.value}}}'
