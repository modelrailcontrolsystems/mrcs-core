"""
Created on 13 Dec 2026

@author: Bruno Beloff (bbeloff@me.com)

An indicator of the next block to be reached, given a heading and turnout configuration.
The length field is the length of the current block as traversed, up to the boundary with the next block.
The next_location field is None if the current block has no exit with the heading, for any turnout configuration.
This is also done by the Route next_block_label(..) method. Here, we can do this without the presence of a route.
The calculation itself is done by the Prolog interpreter.
"""

from collections import OrderedDict
from typing import Any, Self

from mrcs_core.data.json import JSONable
from mrcs_core.equipment.turnout.turnout_configuration import TurnoutConfiguration
from mrcs_core.layout.segment.segment_location import SegmentLocation
from mrcs_core.navigation.navigation import Heading


# --------------------------------------------------------------------------------------------------------------------

class RouteToNext(JSONable):
    """
    an indicator of the next block to be reached, given a heading and turnout configuration
    """


    @classmethod
    def construct_from_prolog(cls, pdict) -> Self:
        heading = Heading.construct_from_prolog(pdict.get('Heading'))
        length = int(pdict.get('Length'))
        configuration = TurnoutConfiguration.construct_from_prolog(pdict.get('ConfOut'))
        pnext = pdict.get('Next')
        next_location = None if pnext == 'none' else SegmentLocation.construct_from_prolog(pnext)

        return cls(heading, length, configuration, next_location)


    @classmethod
    def construct_from_jdict(cls, jdict) -> Self:
        heading = Heading[jdict.get('heading')]
        length = int(jdict.get('length'))
        configuration = TurnoutConfiguration.construct_from_jdict(jdict.get('conf'))
        jnext = jdict.get('next')
        next_location = None if jnext is None else SegmentLocation.construct_from_jdict(jnext)

        return cls(heading, length, configuration, next_location)


    # ----------------------------------------------------------------------------------------------------------------

    def __init__(self, heading: Heading, length: int, configuration: TurnoutConfiguration,
                 next_location: SegmentLocation | None):
        self.__heading = heading
        self.__length = length
        self.__configuration = configuration
        self.__next_location = next_location


    def __eq__(self, other: Any) -> bool:
        try:
            return (self.heading == other.heading and self.length == other.length and
                    self.configuration == other.configuration and self.next_location == other.next_location)
        except (AttributeError, TypeError):
            return False


    # ----------------------------------------------------------------------------------------------------------------

    def as_json(self, **kwargs):
        jdict = OrderedDict()

        jdict['heading'] = self.heading
        jdict['length'] = self.length
        jdict['conf'] = self.configuration
        jdict['next'] = self.next_location

        return jdict


    # ----------------------------------------------------------------------------------------------------------------

    @property
    def heading(self):
        return self.__heading


    @property
    def length(self):
        return self.__length


    @property
    def configuration(self):
        return self.__configuration


    @property
    def next_location(self):
        return self.__next_location


    # ----------------------------------------------------------------------------------------------------------------

    def __str__(self, *args, **kwargs):
        return (f'RouteToNext:{{heading:{self.heading}, length:{self.length}, configuration:{self.configuration}, '
                f'next_location:{self.next_location}}}')
