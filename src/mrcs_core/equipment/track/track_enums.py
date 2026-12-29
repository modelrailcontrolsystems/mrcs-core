"""
Created on 13 Jun 2026

@author: Bruno Beloff (bbeloff@me.com)

The enumerated types used by track equipment

Classes in support of the Rocco Z21 DCC control router station:
https://www.z21.eu/en/products/z21
"""

from enum import IntEnum, unique

from mrcs_core.data.json import JSONable
from mrcs_core.data.meta_enum import ABCMetaEnum


# --------------------------------------------------------------------------------------------------------------------

@unique
class TrackMode(JSONable, IntEnum, metaclass=ABCMetaEnum):
    """
    An enumeration of all the track modes
    """

    POWER_OFF = 0x00
    POWER_ON = 0x01
    PROGRAMMING = 0x02
    SHORT_CIRCUIT = 0x08
    UNKNOWN = 0x82

    COMMAND_ENQUIRE = 0x24
    COMMAND_POWER_OFF = 0x80
    COMMAND_POWER_ON = 0x81


    # ----------------------------------------------------------------------------------------------------------------

    def is_no_power(self) -> bool:
        return self in [TrackMode.POWER_OFF, TrackMode.SHORT_CIRCUIT]


    # ----------------------------------------------------------------------------------------------------------------

    def as_json(self, **kwargs):
        return self.name


    # ----------------------------------------------------------------------------------------------------------------

    def __str__(self, *args, **kwargs):
        return f'{self.name}{{0x{self.value:02x}}}'


# --------------------------------------------------------------------------------------------------------------------

@unique
class LanXTrackMode(JSONable, IntEnum, metaclass=ABCMetaEnum):
    """
    An enumeration of all the LAN_X_STATUS_CHANGED track modes
    """

    POWER_ON = 0x00
    EMERGENCY_STOP = 0x01
    POWER_OFF = 0x02
    SHORT_CIRCUIT = 0x04
    PROGRAMMING = 0x20
    UNKNOWN = 0xff


    # ----------------------------------------------------------------------------------------------------------------

    def as_track_mode(self):
        if self == LanXTrackMode.POWER_OFF:
            return TrackMode.POWER_OFF

        if self == LanXTrackMode.POWER_ON:
            return TrackMode.POWER_ON

        if self == LanXTrackMode.SHORT_CIRCUIT:
            return TrackMode.SHORT_CIRCUIT

        if self == LanXTrackMode.PROGRAMMING:
            return TrackMode.PROGRAMMING

        return TrackMode.UNKNOWN


    # ----------------------------------------------------------------------------------------------------------------

    def as_json(self, **kwargs):
        return self.name


    # ----------------------------------------------------------------------------------------------------------------

    def __str__(self, *args, **kwargs):
        return f'{self.name}{{0x{self.value:02x}}}'
