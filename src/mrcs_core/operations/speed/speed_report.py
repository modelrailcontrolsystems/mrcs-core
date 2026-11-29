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
    def construct(cls, reported_speed: int, actual_speed: float | None) -> Self:
        return cls(time.time(), reported_speed, actual_speed)


    # ----------------------------------------------------------------------------------------------------------------

    def __init__(self, timestamp: float, reported_speed: int, actual_speed: float | None):
        self.__timestamp = timestamp  # timestamp
        self.__reported_speed = reported_speed  # MPU speed units
        self.__actual_speed = actual_speed  # Kph


    def __eq__(self, other: Any):
        try:
            return (self.timestamp == other.timestamp and self.reported_speed == other.reported_speed and
                    self.actual_speed == other.actual_speed)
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
    def actual_speed(self):
        return self.__actual_speed


    # ----------------------------------------------------------------------------------------------------------------

    def __str__(self, *args, **kwargs):
        return (f'SpeedReport:{{timestamp:{self.timestamp}, reported_speed:{self.reported_speed}, '
                f'actual_speed:{self.actual_speed}}}')
