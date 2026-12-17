"""
Created on 13 Dec 2026

@author: Bruno Beloff (bbeloff@me.com)

An indicator of the next block to be reached, given a heading and turnout configuration.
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
        configuration = TurnoutConfiguration.construct_from_prolog(pdict.get('ConfOut'))
        next_location = SegmentLocation.construct_from_prolog(pdict.get('Next'))

        return cls(heading, configuration, next_location)


    @classmethod
    def construct_from_jdict(cls, jdict) -> Self:
        heading = Heading[jdict.get('heading')]
        configuration = TurnoutConfiguration.construct_from_jdict(jdict.get('conf'))
        next_location = SegmentLocation.construct_from_jdict(jdict.get('next'))

        return cls(heading, configuration, next_location)


    # ----------------------------------------------------------------------------------------------------------------

    def __init__(self, heading: Heading, configuration: TurnoutConfiguration, next_location: SegmentLocation):
        self.__heading = heading
        self.__configuration = configuration
        self.__next_location = next_location


    def __eq__(self, other: Any) -> bool:
        try:
            return (self.heading == other.heading and self.configuration == other.configuration and
                    self.next_location == other.next_location)
        except (AttributeError, TypeError):
            return False


    # ----------------------------------------------------------------------------------------------------------------

    def as_json(self, **kwargs):
        jdict = OrderedDict()

        jdict['heading'] = self.heading
        jdict['conf'] = self.configuration
        jdict['next'] = self.next_location

        return jdict


    # ----------------------------------------------------------------------------------------------------------------

    @property
    def heading(self):
        return self.__heading


    @property
    def configuration(self):
        return self.__configuration


    @property
    def next_location(self):
        return self.__next_location


    # ----------------------------------------------------------------------------------------------------------------

    def __str__(self, *args, **kwargs):
        return (f'RouteToNext:{{heading:{self.heading}, configuration:{self.configuration}, '
                f'next_location:{self.next_location}}}')
