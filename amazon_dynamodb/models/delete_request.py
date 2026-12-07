from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .attribute_value import AttributeValue, AttributeValueDict


class DeleteRequest(SdkBaseModel):
    key: dict[str, AttributeValue] = Field(alias="Key")
    """A map of attribute name to attribute values, representing the primary key of the item to delete. All of the
    table's primary key attributes must be specified, and their data types must match those of the table's key
    schema."""


class DeleteRequestDict(TypedDict):
    key: dict[str, AttributeValueDict]
