from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .attribute_value import AttributeValue, AttributeValueDict


class PutRequest(SdkBaseModel):
    item: dict[str, AttributeValue] = Field(alias="Item")
    """A map of attribute name to attribute values, representing the primary key of an item to be processed by PutItem.
    All of the table's primary key attributes must be specified, and their data types must match those of the table's
    key schema. If any attributes are present in the item that are part of an index key schema for the table, their
    types must match the index key schema."""


class PutRequestDict(TypedDict):
    item: dict[str, AttributeValueDict]
