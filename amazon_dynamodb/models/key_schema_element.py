from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.key_type import KeyTypeOrStr


class KeySchemaElement(SdkBaseModel):
    attribute_name: str = Field(alias="AttributeName")
    """The name of a key attribute."""

    key_type: KeyTypeOrStr = Field(alias="KeyType")
    """The role that this key attribute will assume: HASH - partition key RANGE - sort key The partition key of an item
    is also known as its hash attribute. The term "hash attribute" derives from DynamoDB's usage of an internal hash
    function to evenly distribute data items across partitions, based on their partition key values. The sort key of an
    item is also known as its range attribute. The term "range attribute" derives from the way DynamoDB stores items
    with the same partition key physically close together, in sorted order by the sort key value."""


class KeySchemaElementDict(TypedDict):
    attribute_name: str
    key_type: KeyTypeOrStr
