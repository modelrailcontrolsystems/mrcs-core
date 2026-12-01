"""
Created on 24 Oct 2026

@author: Bruno Beloff (bbeloff@me.com)

A route through a Layout, made up of a sequence of segments, together with turnout conditions
"""

from collections import OrderedDict
from typing import Any, Self

from mrcs_core.data.json import JSONable
from mrcs_core.equipment.block.block_enums import BlockHeading
from mrcs_core.equipment.turnout.turnout_configuration import TurnoutConfiguration
from mrcs_core.layout.segment.segment_location import SegmentLocation


# --------------------------------------------------------------------------------------------------------------------

class Route(JSONable):
    """
    a route through a Layout
    """


    @classmethod
    def construct_from_prolog(cls, pdict) -> Self:
        heading = BlockHeading.construct_from_prolog(pdict.get('Dir'))
        length = int(pdict.get('Length'))
        configuration = TurnoutConfiguration.construct_from_prolog(pdict.get('ConfOut'))
        segments = [SegmentLocation.construct_from_prolog(pname) for pname in pdict.get('Route')]

        return cls(heading, length, configuration, segments)


    @classmethod
    def construct_from_jdict(cls, jdict) -> Self:
        heading = BlockHeading[jdict.get('heading')]
        length = int(jdict.get('length'))
        configuration = TurnoutConfiguration.construct_from_jdict(jdict.get('conf'))
        segments = [SegmentLocation.construct_from_jdict(segment) for segment in jdict.get('segments')]

        return cls(heading, length, configuration, segments)


    # ----------------------------------------------------------------------------------------------------------------

    def __init__(self, heading: BlockHeading, length: int, configuration: TurnoutConfiguration,
                 segments: list[SegmentLocation]):
        self.__heading = heading
        self.__length = length
        self.__configuration = configuration
        self.__segments = segments


    def __eq__(self, other: Any):
        try:
            return (self.heading == other.heading and self.length == other.length and
                    self.configuration == other.configuration and self.segments == other.segments)
        except (AttributeError, TypeError):
            return False


    def __lt__(self, other: Any):
        return self.length < other.length


    # ----------------------------------------------------------------------------------------------------------------

    def block_labels(self) -> list[str]:
        return list({segment.block_label for segment in self.segments})


    # ----------------------------------------------------------------------------------------------------------------

    def as_json(self, **kwargs):
        jdict = OrderedDict()

        jdict['heading'] = self.heading
        jdict['length'] = self.length
        jdict['conf'] = self.configuration
        jdict['segments'] = self.segments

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
    def segments(self):
        return self.__segments


    # ----------------------------------------------------------------------------------------------------------------

    def __str__(self, *args, **kwargs):
        segments = '[' + ', '.join(map(str, self.segments)) + ']'

        return (f'Route:{{heading:{self.heading}, length:{self.length}, '
                f'configuration:{self.configuration}, segments:{segments}}}')
