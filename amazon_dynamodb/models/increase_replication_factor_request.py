from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class IncreaseReplicationFactorRequest(SdkBaseModel):
    cluster_name: str = Field(alias="ClusterName")
    """The name of the DAX cluster that will receive additional nodes."""

    new_replication_factor: int = Field(alias="NewReplicationFactor")
    """The new number of nodes for the DAX cluster."""

    availability_zones: Optional[list[str]] = Field(default=UNSET, alias="AvailabilityZones")
    """The Availability Zones (AZs) in which the cluster nodes will be created. All nodes belonging to the cluster are
    placed in these Availability Zones. Use this parameter if you want to distribute the nodes across multiple AZs."""


class IncreaseReplicationFactorRequestDict(TypedDict):
    cluster_name: str
    new_replication_factor: int
    availability_zones: NotRequired[list[str]]
