"""
Created on 18 Oct 2026

@author: Bruno Beloff (bbeloff@me.com)

Translation between python and prolog segments
The length of a turnout segment depends on the position of its turnout, so a turnout segment has its own assertion
"""

from typing import Any

from mrcs_core.layout.segment.segment_location import SegmentLocation


# --------------------------------------------------------------------------------------------------------------------

class PrologSegment(object):
    """
    A segment assertion
    """

    _PREDICATE_ORDER = 0  # the clauses of each predicate must be contiguous when consulted


    # ----------------------------------------------------------------------------------------------------------------

    def __init__(self, location: SegmentLocation, length: int):
        self.__location = location
        self.__length = length


    def __eq__(self, other: Any) -> bool:
        return self.location == other.location and self.length == other.length


    def __lt__(self, other: PrologSegment) -> bool:
        return self._PREDICATE_ORDER < other._PREDICATE_ORDER


    # ----------------------------------------------------------------------------------------------------------------

    @property
    def location(self):
        return self.__location


    @property
    def length(self):
        return self.__length


    # ----------------------------------------------------------------------------------------------------------------

    def __repr__(self):
        return f'segment({self.location.as_prolog_source()}, {self.length}).'


    def __str__(self, *args, **kwargs):
        return f'PrologSegment:{{location:{self.location}, length:{self.length}}}'


# --------------------------------------------------------------------------------------------------------------------

class PrologTurnoutSegment(PrologSegment):
    """
    A turnout segment assertion - the length is the shorter of the two turnout position lengths
    """

    _PREDICATE_ORDER = 1


    # ----------------------------------------------------------------------------------------------------------------

    def __init__(self, location: SegmentLocation, p0_length: int, p1_length: int):
        super().__init__(location, min(p0_length, p1_length))

        self.__p0_length = p0_length
        self.__p1_length = p1_length


    def __eq__(self, other: Any) -> bool:
        try:
            return (self.location == other.location and
                    self.p0_length == other.p0_length and self.p1_length == other.p1_length)
        except AttributeError:
            return False


    # ----------------------------------------------------------------------------------------------------------------

    @property
    def p0_length(self):
        return self.__p0_length


    @property
    def p1_length(self):
        return self.__p1_length


    # ----------------------------------------------------------------------------------------------------------------

    def __repr__(self):
        return f'turnout({self.location.as_prolog_source()}, {self.p0_length}, {self.p1_length}).'


    def __str__(self, *args, **kwargs):
        return (f'PrologTurnoutSegment:{{location:{self.location}, p0_length:{self.p0_length}, '
                f'p1_length:{self.p1_length}}}')
