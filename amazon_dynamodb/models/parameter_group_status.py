from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ParameterGroupStatus(SdkBaseModel):
    parameter_group_name: Optional[str] = Field(default=UNSET, alias="ParameterGroupName")
    """The name of the parameter group."""

    parameter_apply_status: Optional[str] = Field(default=UNSET, alias="ParameterApplyStatus")
    """The status of parameter updates."""

    node_ids_to_reboot: Optional[list[str]] = Field(default=UNSET, alias="NodeIdsToReboot")
    """The node IDs of one or more nodes to be rebooted."""


class ParameterGroupStatusDict(TypedDict):
    parameter_group_name: NotRequired[str]
    parameter_apply_status: NotRequired[str]
    node_ids_to_reboot: NotRequired[list[str]]
