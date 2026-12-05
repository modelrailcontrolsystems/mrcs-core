"""
Created on 5 Dec 2026

@author: Bruno Beloff (bbeloff@me.com)

A component of a route
The length field indicates the length covered from the start of the initial segment, up to the boundary of the
given segment. The length of the first segment is therefore always 0.
"""

from collections import OrderedDict
from typing import Any, Self

from mrcs_core.data.json import JSONable
from mrcs_core.layout.segment.segment_location import SegmentLocation


# --------------------------------------------------------------------------------------------------------------------

class Waypoint(JSONable):
    """
    a component of a route
    """


    @classmethod
    def construct_from_prolog(cls, pdict) -> Self:
        segment = SegmentLocation.construct_from_prolog(pdict[0])
        length = int(pdict[1])

        return cls(segment, length)


    @classmethod
    def construct_from_jdict(cls, jdict) -> Self:
        segment = SegmentLocation.construct_from_jdict(jdict.get('segment'))
        length = int(jdict.get('length'))

        return cls(segment, length)


    # ----------------------------------------------------------------------------------------------------------------

    def __init__(self, segment: SegmentLocation, length: int):
        self.__segment = segment
        self.__length = length


    def __eq__(self, other: Any):
        try:
            return self.segment == other.segment and self.length == other.length
        except (AttributeError, TypeError):
            return False


    # ----------------------------------------------------------------------------------------------------------------

    def as_json(self, **kwargs):
        jdict = OrderedDict()

        jdict['segment'] = self.segment
        jdict['length'] = self.length

        return jdict


    # ----------------------------------------------------------------------------------------------------------------

    @property
    def segment(self):
        return self.__segment


    @property
    def length(self):
        return self.__length


    # ----------------------------------------------------------------------------------------------------------------

    def __str__(self, *args, **kwargs):
        return f'Waypoint:{{segment:{self.segment}, length:{self.length}}}'
