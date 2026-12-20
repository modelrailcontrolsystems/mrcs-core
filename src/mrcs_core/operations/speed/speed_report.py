"""
Created on 25 Oct 2026

@author: Bruno Beloff (bbeloff@me.com)

The recording of a single MPUStatus report during a speed run
"""

import time
from typing import Any, Self


# --------------------------------------------------------------------------------------------------------------------

class SpeedReport(object):
    """
    the recording of a single MPUStatus report during a speed run
    """


    @classmethod
    def construct(cls, reported_speed: int, world_kph_speed: float | None) -> Self:
        return cls(time.time(), reported_speed, world_kph_speed)


    # ----------------------------------------------------------------------------------------------------------------

    def __init__(self, timestamp: float, reported_speed: int, world_kph_speed: float | None):
        self.__timestamp = timestamp  # timestamp
        self.__reported_speed = reported_speed  # MPU decoder speed units
        self.__world_kph_speed = world_kph_speed  # Kph


    def __eq__(self, other: Any):
        try:
            return (self.timestamp == other.timestamp and self.reported_speed == other.reported_speed and
                    self.world_kph_speed == other.world_kph_speed)
        except (AttributeError, TypeError):
            return False


    def __lt__(self, other: Any):
        return self.timestamp < other.time_offset


    # ----------------------------------------------------------------------------------------------------------------

    @property
    def timestamp(self):
        return round(self.__timestamp, 3)


    @property
    def reported_speed(self):
        return self.__reported_speed


    @property
    def world_kph_speed(self):
        return self.__world_kph_speed


    # ----------------------------------------------------------------------------------------------------------------

    def __str__(self, *args, **kwargs):
        return (f'SpeedReport:{{timestamp:{self.timestamp}, reported_speed:{self.reported_speed}, '
                f'world_kph_speed:{self.world_kph_speed}}}')
