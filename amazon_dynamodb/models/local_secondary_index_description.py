from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .key_schema_element import KeySchemaElement, KeySchemaElementDict
from .projection import Projection, ProjectionDict


class LocalSecondaryIndexDescription(SdkBaseModel):
    index_name: Optional[str] = Field(default=UNSET, alias="IndexName")
    """Represents the name of the local secondary index."""

    key_schema: Optional[list[KeySchemaElement]] = Field(default=UNSET, alias="KeySchema")
    """The complete key schema for the local secondary index, consisting of one or more pairs of attribute names and key
    types: HASH - partition key RANGE - sort key The partition key of an item is also known as its hash attribute. The
    term "hash attribute" derives from DynamoDB's usage of an internal hash function to evenly distribute data items
    across partitions, based on their partition key values. The sort key of an item is also known as its range
    attribute. The term "range attribute" derives from the way DynamoDB stores items with the same partition key
    physically close together, in sorted order"""

    projection: Optional[Projection] = Field(default=UNSET, alias="Projection")
    index_size_bytes: Optional[int] = Field(default=UNSET, alias="IndexSizeBytes")
    """The total size of the specified index, in bytes. DynamoDB updates this value approximately every six hours.
    Recent changes might not be reflected in this value."""

    item_count: Optional[int] = Field(default=UNSET, alias="ItemCount")
    """The number of items in the specified index. DynamoDB updates this value approximately every six hours. Recent
    changes might not be reflected in this value."""

    index_arn: Optional[str] = Field(default=UNSET, alias="IndexArn")
    """The Amazon Resource Name (ARN) that uniquely identifies the index."""


class LocalSecondaryIndexDescriptionDict(TypedDict):
    index_name: NotRequired[str]
    key_schema: NotRequired[list[KeySchemaElementDict]]
    projection: NotRequired[ProjectionDict]
    index_size_bytes: NotRequired[int]
    item_count: NotRequired[int]
    index_arn: NotRequired[str]
