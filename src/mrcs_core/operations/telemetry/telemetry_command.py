"""
Created on 18 Dec 2026

@author: Bruno Beloff (bbeloff@me.com)

The commands accepted by an AlertNode

{
    "type": "TelemetryCommand",
    "action": "PLACE",
    "response_required": false,
    "kwargs": {
        "mpu_label": "MPU1",
        "block_label": "BLK1",
        "offset": 12
    }
}
"""

from mrcs_core.operations.node_command import NodeCommand
from mrcs_core.operations.telemetry.telemetry_action import TelemetryAction


# --------------------------------------------------------------------------------------------------------------------

class TelemetryCommand(NodeCommand[TelemetryAction]):
    """
    the commands accepted by an AlertNode
    """


    @classmethod
    def action_class(cls) -> type[TelemetryAction]:
        return TelemetryAction


    @classmethod
    def construct_PLACE(cls, mpu_label: str, block_label: str, offset: float, response_required: bool = True):
        return cls(TelemetryAction.PLACE, response_required=response_required, mpu_label=mpu_label,
                   block_label=block_label, offset=offset)


    @classmethod
    def construct_LIST_ALL(cls, response_required: bool = True):
        return cls(TelemetryAction.LIST_ALL, response_required=response_required)


    @classmethod
    def construct_DELETE(cls, mpu_label: str, response_required: bool = True):
        return cls(TelemetryAction.DELETE, response_required=response_required, mpu_label=mpu_label)


    # ----------------------------------------------------------------------------------------------------------------

    def __init__(self, action: TelemetryAction, response_required: bool = True, **kwargs):
        super().__init__(action, response_required=response_required, **kwargs)
