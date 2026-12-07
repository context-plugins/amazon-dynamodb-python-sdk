from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .key_schema_element import KeySchemaElement, KeySchemaElementDict
from .on_demand_throughput import OnDemandThroughput, OnDemandThroughputDict
from .projection import Projection, ProjectionDict
from .provisioned_throughput import ProvisionedThroughput, ProvisionedThroughputDict


class GlobalSecondaryIndexInfo(SdkBaseModel):
    index_name: Optional[str] = Field(default=UNSET, alias="IndexName")
    """The name of the global secondary index."""

    key_schema: Optional[list[KeySchemaElement]] = Field(default=UNSET, alias="KeySchema")
    """The complete key schema for a global secondary index, which consists of one or more pairs of attribute names and
    key types: HASH - partition key RANGE - sort key The partition key of an item is also known as its hash attribute.
    The term "hash attribute" derives from DynamoDB's usage of an internal hash function to evenly distribute data items
    across partitions, based on their partition key values. The sort key of an item is also known as its range
    attribute. The term "range attribute" derives from the way DynamoDB stores items with the same partition key
    physically close together, in sorted or"""

    projection: Optional[Projection] = Field(default=UNSET, alias="Projection")
    provisioned_throughput: Optional[ProvisionedThroughput] = Field(default=UNSET, alias="ProvisionedThroughput")
    on_demand_throughput: Optional[OnDemandThroughput] = Field(default=UNSET, alias="OnDemandThroughput")


class GlobalSecondaryIndexInfoDict(TypedDict):
    index_name: NotRequired[str]
    key_schema: NotRequired[list[KeySchemaElementDict]]
    projection: NotRequired[ProjectionDict]
    provisioned_throughput: NotRequired[ProvisionedThroughputDict]
    on_demand_throughput: NotRequired[OnDemandThroughputDict]
