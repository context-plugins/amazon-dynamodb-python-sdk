from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .attribute_value import AttributeValue, AttributeValueDict


class ItemResponse(SdkBaseModel):
    item: Optional[dict[str, AttributeValue]] = Field(default=UNSET, alias="Item")
    """Map of attribute data consisting of the data type and attribute value."""


class ItemResponseDict(TypedDict):
    item: NotRequired[dict[str, AttributeValueDict]]
