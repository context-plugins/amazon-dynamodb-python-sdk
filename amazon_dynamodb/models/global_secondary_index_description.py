from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.index_status import IndexStatusOrStr
from .global_secondary_index_warm_throughput_description import (
    GlobalSecondaryIndexWarmThroughputDescription,
    GlobalSecondaryIndexWarmThroughputDescriptionDict,
)
from .key_schema_element import KeySchemaElement, KeySchemaElementDict
from .on_demand_throughput import OnDemandThroughput, OnDemandThroughputDict
from .projection import Projection, ProjectionDict
from .provisioned_throughput_description import ProvisionedThroughputDescription, ProvisionedThroughputDescriptionDict


class GlobalSecondaryIndexDescription(SdkBaseModel):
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
    index_status: Optional[IndexStatusOrStr] = Field(default=UNSET, alias="IndexStatus")
    """The current state of the global secondary index: CREATING - The index is being created. UPDATING - The index is
    being updated. DELETING - The index is being deleted. ACTIVE - The index is ready for use."""

    backfilling: Optional[bool] = Field(default=UNSET, alias="Backfilling")
    """Indicates whether the index is currently backfilling. Backfilling is the process of reading items from the table
    and determining whether they can be added to the index. (Not all items will qualify: For example, a partition key
    cannot have any duplicate values.) If an item can be added to the index, DynamoDB will do so. After all items have
    been processed, the backfilling operation is complete and Backfilling is false. You can delete an index that is
    being created during the Backfilling phase when IndexStatus is set to CREATING and Backfilling is true. You can't
    delete the index that is being c"""

    provisioned_throughput: Optional[ProvisionedThroughputDescription] = Field(
        default=UNSET, alias="ProvisionedThroughput"
    )
    index_size_bytes: Optional[int] = Field(default=UNSET, alias="IndexSizeBytes")
    """The total size of the specified index, in bytes. DynamoDB updates this value approximately every six hours.
    Recent changes might not be reflected in this value."""

    item_count: Optional[int] = Field(default=UNSET, alias="ItemCount")
    """The number of items in the specified index. DynamoDB updates this value approximately every six hours. Recent
    changes might not be reflected in this value."""

    index_arn: Optional[str] = Field(default=UNSET, alias="IndexArn")
    """The Amazon Resource Name (ARN) that uniquely identifies the index."""

    on_demand_throughput: Optional[OnDemandThroughput] = Field(default=UNSET, alias="OnDemandThroughput")
    warm_throughput: Optional[GlobalSecondaryIndexWarmThroughputDescription] = Field(
        default=UNSET, alias="WarmThroughput"
    )


class GlobalSecondaryIndexDescriptionDict(TypedDict):
    index_name: NotRequired[str]
    key_schema: NotRequired[list[KeySchemaElementDict]]
    projection: NotRequired[ProjectionDict]
    index_status: NotRequired[IndexStatusOrStr]
    backfilling: NotRequired[bool]
    provisioned_throughput: NotRequired[ProvisionedThroughputDescriptionDict]
    index_size_bytes: NotRequired[int]
    item_count: NotRequired[int]
    index_arn: NotRequired[str]
    on_demand_throughput: NotRequired[OnDemandThroughputDict]
    warm_throughput: NotRequired[GlobalSecondaryIndexWarmThroughputDescriptionDict]
