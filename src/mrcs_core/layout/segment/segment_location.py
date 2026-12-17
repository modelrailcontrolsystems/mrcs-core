"""
Created on 12 Sep 2026

@author: Bruno Beloff (bbeloff@me.com)

A location on a layout, identifying a segment within a block
"""

from typing import Any, Self

from mrcs_core.data.dot import Dot
from mrcs_core.data.json import JSONable


# --------------------------------------------------------------------------------------------------------------------

class SegmentLocation(JSONable):
    """
    A location on a layout
    """


    @classmethod
    def construct_from_dot_path(cls, path: str) -> Self:
        nodes = Dot.nodes(path)
        if len(nodes) != 2 or not nodes[0] or not nodes[1]:
            raise ValueError(path)

        return cls(nodes[0], nodes[1])


    @classmethod
    def construct_from_prolog(cls, pair) -> Self:
        if len(pair) != 2 or not pair[0] or not pair[1]:
            raise ValueError(pair)

        return cls(pair[0].upper(), pair[1].upper())


    @classmethod
    def construct_from_jdict(cls, jdict) -> Self:
        return cls.construct_from_dot_path(jdict)


    # ----------------------------------------------------------------------------------------------------------------

    def __init__(self, block_label: str, segment_label: str):
        self.__block_label = block_label
        self.__segment_label = segment_label


    def __hash__(self):
        return hash((self.block_label, self.segment_label))


    def __eq__(self, other: Any):
        try:
            return self.block_label == other.block_label and self.segment_label == other.segment_label
        except (AttributeError, TypeError):
            return False


    def __lt__(self, other: Any):
        if self.block_label < other.block_label:
            return True

        if self.block_label > other.block_label:
            return False

        return self.segment_label < other.segment_label


    # ----------------------------------------------------------------------------------------------------------------

    def as_prolog(self):
        """
        janus form - a (block, segment) tuple, which janus maps to the prolog pair Block-Segment
        """
        return self.block_label.lower(), self.segment_label.lower()


    def as_prolog_source(self):
        """
        source form - for prolog facts and rules
        """
        return '-'.join(self.as_prolog())


    # ----------------------------------------------------------------------------------------------------------------

    def as_json(self, **kwargs):
        return self.dot_path


    # ----------------------------------------------------------------------------------------------------------------

    @property
    def block_label(self):
        return self.__block_label


    @property
    def segment_label(self):
        return self.__segment_label


    # ----------------------------------------------------------------------------------------------------------------


    @property
    def dot_path(self):
        return Dot.path(self.block_label, self.segment_label)


    def __str__(self, *args, **kwargs):
        return f'SegmentLocation:{{block_label:{self.block_label}, segment_label:{self.segment_label}}}'
