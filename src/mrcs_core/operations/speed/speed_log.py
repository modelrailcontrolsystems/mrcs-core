"""
Created on 25 Oct 2026

@author: Bruno Beloff (bbeloff@me.com)

The recording of a single run along a track block

The SpeedLog start() method should be used to record the starting timestamp when the MPU enters the block.
Any reported change in speed that takes place during the run should be recorded with
mark(reported_speed, world_kph_speed).

When the MPU reaches the start of the subsequent block, a final mark(reported_speed) call should be made.
"""

import time
from typing import Any, Self

from mrcs_core.equipment.motive_power_unit.mpu_status import MPUStatus
from mrcs_core.operations.speed.speed_report import SpeedReport


# --------------------------------------------------------------------------------------------------------------------

class SpeedLog(object):
    """
    The record of a single run along a track block
    """


    @classmethod
    def start(cls, mpu_status: MPUStatus) -> Self:
        return cls(SpeedReport.construct(mpu_status.reported_speed, mpu_status.world_kph_speed))


    # ----------------------------------------------------------------------------------------------------------------

    def __init__(self, *reports: SpeedReport):
        self.__reports = list(reports)


    def __len__(self):
        return len(self.reports)


    def __eq__(self, other: Any):
        try:
            return self.reports == other.reports
        except (AttributeError, TypeError):
            return False


    # ----------------------------------------------------------------------------------------------------------------

    def mark(self, mpu_status: MPUStatus) -> None:
        self.reports.append(SpeedReport.construct(mpu_status.reported_speed, mpu_status.world_kph_speed))


    @property
    def average_reported_speed(self) -> float:
        if len(self) < 1:
            raise ValueError('insufficient data to calculate average reported speed')

        total_elapsed_time = self.total_elapsed_time
        average_speed = 0

        for i in range(1, len(self.reports), 1):
            elapsed_time = self.reports[i].timestamp - self.reports[i - 1].timestamp
            proportion = elapsed_time / total_elapsed_time
            weighted_speed = self.reports[i].reported_speed * proportion
            average_speed += weighted_speed

        return round(average_speed, 3)


    @property
    def average_world_kph_speed(self) -> float | None:
        if len(self) < 1:
            raise ValueError('insufficient data to calculate average actual speed')

        if not self.__has_all_world_kph_speeds():
            return None

        total_elapsed_time = self.total_elapsed_time
        average_speed = 0

        for i in range(1, len(self.reports), 1):
            elapsed_time = self.reports[i].timestamp - self.reports[i - 1].timestamp
            proportion = elapsed_time / total_elapsed_time
            weighted_speed = self.reports[i].world_kph_speed * proportion
            average_speed += weighted_speed

        return round(average_speed, 3)


    def __has_all_world_kph_speeds(self):
        for report in self.reports:
            if report.world_kph_speed is None:
                return False

        return True


    @property
    def elapsed_time(self):
        return round(time.time() - self.reports[0].timestamp, 3)


    @property
    def total_elapsed_time(self) -> float:
        return round(self.reports[-1].timestamp - self.reports[0].timestamp, 3)


    # ----------------------------------------------------------------------------------------------------------------

    @property
    def reports(self):
        return self.__reports


    # ----------------------------------------------------------------------------------------------------------------

    def __str__(self, *args, **kwargs):
        reports = '[' + ', '.join(map(str, self.reports)) + ']'
        return f'SpeedLog:{{reports:{reports}}}'
