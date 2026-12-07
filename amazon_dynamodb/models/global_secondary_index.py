from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .key_schema_element import KeySchemaElement, KeySchemaElementDict
from .on_demand_throughput import OnDemandThroughput, OnDemandThroughputDict
from .projection import Projection, ProjectionDict
from .provisioned_throughput import ProvisionedThroughput, ProvisionedThroughputDict
from .warm_throughput import WarmThroughput, WarmThroughputDict


class GlobalSecondaryIndex(SdkBaseModel):
    index_name: str = Field(alias="IndexName")
    """The name of the global secondary index. The name must be unique among all other indexes on this table."""

    key_schema: list[KeySchemaElement] = Field(alias="KeySchema")
    """The complete key schema for a global secondary index, which consists of one or more pairs of attribute names and
    key types: HASH - partition key RANGE - sort key The partition key of an item is also known as its hash attribute.
    The term "hash attribute" derives from DynamoDB's usage of an internal hash function to evenly distribute data items
    across partitions, based on their partition key values. The sort key of an item is also known as its range
    attribute. The term "range attribute" derives from the way DynamoDB stores items with the same partition key
    physically close together, in sorted or"""

    projection: Projection = Field(alias="Projection")
    provisioned_throughput: Optional[ProvisionedThroughput] = Field(default=UNSET, alias="ProvisionedThroughput")
    on_demand_throughput: Optional[OnDemandThroughput] = Field(default=UNSET, alias="OnDemandThroughput")
    warm_throughput: Optional[WarmThroughput] = Field(default=UNSET, alias="WarmThroughput")


class GlobalSecondaryIndexDict(TypedDict):
    index_name: str
    key_schema: list[KeySchemaElementDict]
    projection: ProjectionDict
    provisioned_throughput: NotRequired[ProvisionedThroughputDict]
    on_demand_throughput: NotRequired[OnDemandThroughputDict]
    warm_throughput: NotRequired[WarmThroughputDict]
