"""
Created on 18 Dec 2026

@author: Bruno Beloff (bbeloff@me.com)

An ACK / NACK + data in response to an ActionCommand

{
    "type": "TelemetryResponse",
    "action": "RESOLVE",
    "error": "this is an error"
}
"""

from typing import Any

from mrcs_core.operations.node_response import NodeResponse
from mrcs_core.operations.telemetry.telemetry_action import TelemetryAction


# --------------------------------------------------------------------------------------------------------------------

class TelemetryResponse(NodeResponse[TelemetryAction]):
    """
    an ACK / NACK + data in response to an ActionCommand
    """


    @classmethod
    def action_class(cls) -> type[TelemetryAction]:
        return TelemetryAction


    # ----------------------------------------------------------------------------------------------------------------

    def __init__(self, action: TelemetryAction, error: str | None = None, payload: Any = None):
        super().__init__(action, error=error, payload=payload)
