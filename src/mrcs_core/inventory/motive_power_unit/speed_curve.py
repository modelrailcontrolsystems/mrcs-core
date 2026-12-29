"""
Created on 28 Nov 2026

@author: Bruno Beloff (bbeloff@me.com)

Conversion from MPU reported speed to actual Kph.

The curve is piecewise linear - a list of points, each relating an average reported speed (ars) to a measured world
speed in Kph. Speeds between points are interpolated, speeds beyond the first or last point are extrapolated along the
first or last segment. The points can be obtained using the mrcs_control_speed_trial CLU.

{
    "points": [
        {
            "ars": 4.0,
            "world_kph_speed": 6.4
        },
        {
            "ars": 8.0,
            "world_kph_speed": 12.3
        },
        {
            "ars": 12.0,
            "world_kph_speed": 18.1
        }
    ]
}
"""

from collections import OrderedDict
from itertools import pairwise
from typing import Any, Self

from mrcs_core.data.json import JSONable


# --------------------------------------------------------------------------------------------------------------------

class SpeedCurvePoint(JSONable):
    """
    an average reported speed (ars), with the measured world speed in Kph
    """


    @classmethod
    def construct_from_jdict(cls, jdict) -> Self:
        ars = float(jdict.get('ars'))
        world_kph_speed = float(jdict.get('world_kph_speed'))

        return cls(ars, world_kph_speed)


    # ----------------------------------------------------------------------------------------------------------------

    def __init__(self, ars: float, world_kph_speed: float):
        self.__ars = ars
        self.__world_kph_speed = world_kph_speed


    def __eq__(self, other: Any) -> bool:
        try:
            return self.ars == other.ars and self.world_kph_speed == other.world_kph_speed
        except (AttributeError, TypeError):
            return False


    def __lt__(self, other: Any) -> bool:
        return self.ars < other.ars


    # ----------------------------------------------------------------------------------------------------------------

    def as_json(self, **kwargs):
        jdict = OrderedDict()

        jdict['ars'] = self.ars
        jdict['world_kph_speed'] = self.world_kph_speed

        return jdict


    # ----------------------------------------------------------------------------------------------------------------

    @property
    def ars(self) -> float:
        return self.__ars


    @property
    def world_kph_speed(self) -> float:
        return self.__world_kph_speed


    # ----------------------------------------------------------------------------------------------------------------

    def __str__(self, *args, **kwargs):
        return f'SpeedCurvePoint:{{ars:{self.ars}, world_kph_speed:{self.world_kph_speed}}}'


# --------------------------------------------------------------------------------------------------------------------

class SpeedCurve(JSONable):
    """
    conversion from MPU reported speed to actual Kph
    """


    @classmethod
    def construct_from_jdict(cls, jdict) -> Self | None:
        if jdict is None:
            return None

        points = [SpeedCurvePoint.construct_from_jdict(point_jdict) for point_jdict in jdict.get('points', [])]

        return cls(*points)


    # ----------------------------------------------------------------------------------------------------------------

    def __init__(self, *points: SpeedCurvePoint):
        if len(points) < 2:
            raise ValueError(f'a SpeedCurve requires at least two points, got {len(points)}')

        self.__points = tuple(sorted(points))

        # for lower, upper in pairwise(self.__points):
        #     print(f'lower:{lower}, upper:{upper}')
        #     if lower.ars == upper.ars:
        #         raise ValueError(f'duplicate ars: {lower.ars}')


    def __eq__(self, other: Any) -> bool:
        try:
            return self.points == other.points
        except (AttributeError, TypeError):
            return False


    # ----------------------------------------------------------------------------------------------------------------

    def world_kph_speed(self, reported_speed: int) -> float:
        if reported_speed == 0:
            return 0.0

        lower, upper = self.__segment(reported_speed)
        slope = (upper.world_kph_speed - lower.world_kph_speed) / (upper.ars - lower.ars)
        world_kph_speed = lower.world_kph_speed + (reported_speed - lower.ars) * slope

        return round(max(world_kph_speed, 0.0), 1)  # extrapolation below the first point must not go negative


    def __segment(self, reported_speed: int) -> tuple[SpeedCurvePoint, SpeedCurvePoint]:
        # the segment containing reported_speed - the first and last segments are extended beyond the points
        for lower, upper in pairwise(self.points):
            if reported_speed <= upper.ars:
                return lower, upper

        return self.points[-2], self.points[-1]


    # ----------------------------------------------------------------------------------------------------------------

    def as_json(self, **kwargs):
        jdict = OrderedDict()

        jdict['points'] = self.points

        return jdict


    # ----------------------------------------------------------------------------------------------------------------

    @property
    def points(self) -> tuple[SpeedCurvePoint, ...]:
        return self.__points


    # ----------------------------------------------------------------------------------------------------------------

    def __str__(self, *args, **kwargs):
        points = '[' + ', '.join(map(str, self.points)) + ']'
        return f'SpeedCurve:{{points:{points}}}'
