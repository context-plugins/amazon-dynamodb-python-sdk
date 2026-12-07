from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .on_demand_throughput import OnDemandThroughput, OnDemandThroughputDict
from .provisioned_throughput import ProvisionedThroughput, ProvisionedThroughputDict
from .warm_throughput import WarmThroughput, WarmThroughputDict


class UpdateGlobalSecondaryIndexAction(SdkBaseModel):
    index_name: str = Field(alias="IndexName")
    """The name of the global secondary index to be updated."""

    provisioned_throughput: Optional[ProvisionedThroughput] = Field(default=UNSET, alias="ProvisionedThroughput")
    on_demand_throughput: Optional[OnDemandThroughput] = Field(default=UNSET, alias="OnDemandThroughput")
    warm_throughput: Optional[WarmThroughput] = Field(default=UNSET, alias="WarmThroughput")


class UpdateGlobalSecondaryIndexActionDict(TypedDict):
    index_name: str
    provisioned_throughput: NotRequired[ProvisionedThroughputDict]
    on_demand_throughput: NotRequired[OnDemandThroughputDict]
    warm_throughput: NotRequired[WarmThroughputDict]
