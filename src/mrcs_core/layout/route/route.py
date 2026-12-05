"""
Created on 24 Oct 2026

@author: Bruno Beloff (bbeloff@me.com)

A route through a Layout, made up of a sequence of waypoints, together with turnout conditions
The length field indicates the total length of the jouney, including all of
both the start and end segments.
"""

from collections import OrderedDict
from typing import Any, Self

from mrcs_core.data.json import JSONable
from mrcs_core.equipment.block.block_enums import BlockHeading
from mrcs_core.equipment.turnout.turnout_configuration import TurnoutConfiguration
from mrcs_core.layout.route.waypoint import Waypoint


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
        waypoints = [Waypoint.construct_from_prolog(pname) for pname in pdict.get('Route')]

        return cls(heading, length, configuration, waypoints)


    @classmethod
    def construct_from_jdict(cls, jdict) -> Self:
        heading = BlockHeading[jdict.get('heading')]
        length = int(jdict.get('length'))
        configuration = TurnoutConfiguration.construct_from_jdict(jdict.get('conf'))
        waypoints = [Waypoint.construct_from_jdict(waypoint) for waypoint in jdict.get('waypoints')]

        return cls(heading, length, configuration, waypoints)


    # ----------------------------------------------------------------------------------------------------------------

    def __init__(self, heading: BlockHeading, length: int, configuration: TurnoutConfiguration,
                 waypoints: list[Waypoint]):
        self.__heading = heading
        self.__length = length
        self.__configuration = configuration
        self.__waypoints = waypoints


    def __eq__(self, other: Any):
        try:
            return (self.heading == other.heading and self.length == other.length and
                    self.configuration == other.configuration and self.waypoints == other.waypoints)
        except (AttributeError, TypeError):
            return False


    def __lt__(self, other: Any):
        return self.length < other.length


    # ----------------------------------------------------------------------------------------------------------------

    def block_labels(self) -> list[str]:
        labels = OrderedDict()
        for waypoint in self.waypoints:
            labels[waypoint.segment.block_label] = True

        return list(labels.keys())


    def next_block_label(self, current_block_label: str) -> str | None:
        found_current = False
        for waypoint in self.waypoints:
            if not found_current and waypoint.segment.block_label == current_block_label:
                found_current = True
                continue

            if found_current and waypoint.segment.block_label != current_block_label:
                return waypoint.segment.block_label

        if not found_current:
            raise KeyError(current_block_label)

        return None


    # ----------------------------------------------------------------------------------------------------------------

    def as_json(self, **kwargs):
        jdict = OrderedDict()

        jdict['heading'] = self.heading
        jdict['length'] = self.length
        jdict['conf'] = self.configuration
        jdict['waypoints'] = self.waypoints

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
    def waypoints(self):
        return self.__waypoints


    # ----------------------------------------------------------------------------------------------------------------

    def __str__(self, *args, **kwargs):
        waypoints = '[' + ', '.join(map(str, self.waypoints)) + ']'

        return (f'Route:{{heading:{self.heading}, length:{self.length}, '
                f'configuration:{self.configuration}, waypoints:{waypoints}}}')
