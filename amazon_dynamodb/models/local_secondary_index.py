from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .key_schema_element import KeySchemaElement, KeySchemaElementDict
from .projection import Projection, ProjectionDict


class LocalSecondaryIndex(SdkBaseModel):
    index_name: str = Field(alias="IndexName")
    """The name of the local secondary index. The name must be unique among all other indexes on this table."""

    key_schema: list[KeySchemaElement] = Field(alias="KeySchema")
    """The complete key schema for the local secondary index, consisting of one or more pairs of attribute names and key
    types: HASH - partition key RANGE - sort key The partition key of an item is also known as its hash attribute. The
    term "hash attribute" derives from DynamoDB's usage of an internal hash function to evenly distribute data items
    across partitions, based on their partition key values. The sort key of an item is also known as its range
    attribute. The term "range attribute" derives from the way DynamoDB stores items with the same partition key
    physically close together, in sorted order"""

    projection: Projection = Field(alias="Projection")


class LocalSecondaryIndexDict(TypedDict):
    index_name: str
    key_schema: list[KeySchemaElementDict]
    projection: ProjectionDict
