from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DecreaseReplicationFactorRequest(SdkBaseModel):
    cluster_name: str = Field(alias="ClusterName")
    """The name of the DAX cluster from which you want to remove nodes."""

    new_replication_factor: int = Field(alias="NewReplicationFactor")
    """The new number of nodes for the DAX cluster."""

    availability_zones: Optional[list[str]] = Field(default=UNSET, alias="AvailabilityZones")
    """The Availability Zone(s) from which to remove nodes."""

    node_ids_to_remove: Optional[list[str]] = Field(default=UNSET, alias="NodeIdsToRemove")
    """The unique identifiers of the nodes to be removed from the cluster."""


class DecreaseReplicationFactorRequestDict(TypedDict):
    cluster_name: str
    new_replication_factor: int
    availability_zones: NotRequired[list[str]]
    node_ids_to_remove: NotRequired[list[str]]
