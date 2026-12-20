"""
Created on 18 Dec 2026

@author: Bruno Beloff (bbeloff@me.com)

The actions implemented by the TelemetryNode
"""

from enum import StrEnum, unique


# --------------------------------------------------------------------------------------------------------------------

@unique
class TelemetryAction(StrEnum):
    """
    the actions accepted by the TelemetryNode
    """

    UNKNOWN = 'UNKNOWN'

    PLACE = 'PLACE'
    LIST_ALL = 'LIST_ALL'
    DELETE = 'DELETE'
