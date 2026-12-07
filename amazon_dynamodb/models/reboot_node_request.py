from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class RebootNodeRequest(SdkBaseModel):
    cluster_name: str = Field(alias="ClusterName")
    """The name of the DAX cluster containing the node to be rebooted."""

    node_id: str = Field(alias="NodeId")
    """The system-assigned ID of the node to be rebooted."""


class RebootNodeRequestDict(TypedDict):
    cluster_name: str
    node_id: str
