from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .dax_endpoint import DaxEndpoint, DaxEndpointDict


class Node(SdkBaseModel):
    node_id: Optional[str] = Field(default=UNSET, alias="NodeId")
    """A system-generated identifier for the node."""

    endpoint: Optional[DaxEndpoint] = Field(default=UNSET, alias="Endpoint")
    node_create_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="NodeCreateTime")
    """The date and time (in UNIX epoch format) when the node was launched."""

    availability_zone: Optional[str] = Field(default=UNSET, alias="AvailabilityZone")
    """The Availability Zone (AZ) in which the node has been deployed."""

    node_status: Optional[str] = Field(default=UNSET, alias="NodeStatus")
    """The current status of the node. For example: available."""

    parameter_group_status: Optional[str] = Field(default=UNSET, alias="ParameterGroupStatus")
    """The status of the parameter group associated with this node. For example, in-sync."""


class NodeDict(TypedDict):
    node_id: NotRequired[str]
    endpoint: NotRequired[DaxEndpointDict]
    node_create_time: NotRequired[RFC3339DateTime]
    availability_zone: NotRequired[str]
    node_status: NotRequired[str]
    parameter_group_status: NotRequired[str]
