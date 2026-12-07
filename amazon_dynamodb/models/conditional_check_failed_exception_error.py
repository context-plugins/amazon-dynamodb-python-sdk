from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .attribute_value import AttributeValue, AttributeValueDict


class ConditionalCheckFailedExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET
    """The conditional request failed."""

    item: Optional[dict[str, AttributeValue]] = Field(default=UNSET, alias="Item")
    """Item which caused the ConditionalCheckFailedException."""


class ConditionalCheckFailedExceptionErrorDict(TypedDict):
    message: NotRequired[str]
    item: NotRequired[dict[str, AttributeValueDict]]
