from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .key_schema_element import KeySchemaElement, KeySchemaElementDict
from .on_demand_throughput import OnDemandThroughput, OnDemandThroughputDict
from .projection import Projection, ProjectionDict
from .provisioned_throughput import ProvisionedThroughput, ProvisionedThroughputDict
from .warm_throughput import WarmThroughput, WarmThroughputDict


class CreateGlobalSecondaryIndexAction(SdkBaseModel):
    index_name: str = Field(alias="IndexName")
    """The name of the global secondary index to be created."""

    key_schema: list[KeySchemaElement] = Field(alias="KeySchema")
    """The key schema for the global secondary index. Global secondary index supports up to 4 partition and up to 4 sort
    keys."""

    projection: Projection = Field(alias="Projection")
    provisioned_throughput: Optional[ProvisionedThroughput] = Field(default=UNSET, alias="ProvisionedThroughput")
    on_demand_throughput: Optional[OnDemandThroughput] = Field(default=UNSET, alias="OnDemandThroughput")
    warm_throughput: Optional[WarmThroughput] = Field(default=UNSET, alias="WarmThroughput")


class CreateGlobalSecondaryIndexActionDict(TypedDict):
    index_name: str
    key_schema: list[KeySchemaElementDict]
    projection: ProjectionDict
    provisioned_throughput: NotRequired[ProvisionedThroughputDict]
    on_demand_throughput: NotRequired[OnDemandThroughputDict]
    warm_throughput: NotRequired[WarmThroughputDict]
