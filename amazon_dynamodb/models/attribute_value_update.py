from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .attribute_value import AttributeValue, AttributeValueDict
from .enums.action import ActionOrStr


class AttributeValueUpdate(SdkBaseModel):
    value: Optional[AttributeValue] = Field(default=UNSET, alias="Value")
    """Exactly one member is set."""

    action: Optional[ActionOrStr] = Field(default=UNSET, alias="Action")
    """Specifies how to perform the update. Valid values are PUT (default), DELETE, and ADD. The behavior depends on
    whether the specified primary key already exists in the table. If an item with the specified Key is found in the
    table: PUT - Adds the specified attribute to the item. If the attribute already exists, it is replaced by the new
    value. DELETE - If no value is specified, the attribute and its value are removed from the item. The data type of
    the specified value must match the existing value's data type. If a set of values is specified, then those values
    are subtracted from the old set. Fo"""


class AttributeValueUpdateDict(TypedDict):
    value: NotRequired[AttributeValueDict]
    action: NotRequired[ActionOrStr]
