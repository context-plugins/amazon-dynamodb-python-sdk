from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .on_demand_throughput_override import OnDemandThroughputOverride, OnDemandThroughputOverrideDict
from .provisioned_throughput_override import ProvisionedThroughputOverride, ProvisionedThroughputOverrideDict


class ReplicaGlobalSecondaryIndex(SdkBaseModel):
    index_name: str = Field(alias="IndexName")
    """The name of the global secondary index."""

    provisioned_throughput_override: Optional[ProvisionedThroughputOverride] = Field(
        default=UNSET, alias="ProvisionedThroughputOverride"
    )
    on_demand_throughput_override: Optional[OnDemandThroughputOverride] = Field(
        default=UNSET, alias="OnDemandThroughputOverride"
    )


class ReplicaGlobalSecondaryIndexDict(TypedDict):
    index_name: str
    provisioned_throughput_override: NotRequired[ProvisionedThroughputOverrideDict]
    on_demand_throughput_override: NotRequired[OnDemandThroughputOverrideDict]
