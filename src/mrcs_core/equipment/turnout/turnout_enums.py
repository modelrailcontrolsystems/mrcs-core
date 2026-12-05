"""
Created on 13 Jun 2026

@author: Bruno Beloff (bbeloff@me.com)

An enumeration of all the turnout positions

Classes in support of the Rocco Z21 DCC control router station:
https://www.z21.eu/en/products/z21

Based on code:
https://github.com/botmonster/z21aio/tree/main
https://gitlab.com/z21-fpm/z21_python
"""

from enum import IntEnum, unique

from mrcs_core.data.json import JSONable
from mrcs_core.data.meta_enum import ABCMetaEnum


# --------------------------------------------------------------------------------------------------------------------

@unique
class TurnoutPosition(JSONable, IntEnum, metaclass=ABCMetaEnum):
    """
    An enumeration of all the turnout positions
    """

    UNKNOWN = 0
    P0 = 1
    P1 = 2
    INVALID = 3


    @classmethod
    def construct_from_prolog(cls, pname: str):
        return TurnoutPosition[pname.upper()]


    # ----------------------------------------------------------------------------------------------------------------

    def is_valid(self) -> bool:
        return self == TurnoutPosition.P0 or self == TurnoutPosition.P1


    # ----------------------------------------------------------------------------------------------------------------

    def as_prolog(self):
        return self.name.lower()


    def as_json(self, **kwargs):
        return self.name


    # ----------------------------------------------------------------------------------------------------------------

    def __str__(self, *args, **kwargs):
        return f'{self.name}{{{self.value}}}'
