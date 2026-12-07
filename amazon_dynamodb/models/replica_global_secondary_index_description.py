from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .global_secondary_index_warm_throughput_description import (
    GlobalSecondaryIndexWarmThroughputDescription,
    GlobalSecondaryIndexWarmThroughputDescriptionDict,
)
from .on_demand_throughput_override import OnDemandThroughputOverride, OnDemandThroughputOverrideDict
from .provisioned_throughput_override import ProvisionedThroughputOverride, ProvisionedThroughputOverrideDict


class ReplicaGlobalSecondaryIndexDescription(SdkBaseModel):
    index_name: Optional[str] = Field(default=UNSET, alias="IndexName")
    """The name of the global secondary index."""

    provisioned_throughput_override: Optional[ProvisionedThroughputOverride] = Field(
        default=UNSET, alias="ProvisionedThroughputOverride"
    )
    on_demand_throughput_override: Optional[OnDemandThroughputOverride] = Field(
        default=UNSET, alias="OnDemandThroughputOverride"
    )
    warm_throughput: Optional[GlobalSecondaryIndexWarmThroughputDescription] = Field(
        default=UNSET, alias="WarmThroughput"
    )


class ReplicaGlobalSecondaryIndexDescriptionDict(TypedDict):
    index_name: NotRequired[str]
    provisioned_throughput_override: NotRequired[ProvisionedThroughputOverrideDict]
    on_demand_throughput_override: NotRequired[OnDemandThroughputOverrideDict]
    warm_throughput: NotRequired[GlobalSecondaryIndexWarmThroughputDescriptionDict]
