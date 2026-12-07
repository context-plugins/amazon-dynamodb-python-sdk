from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DaxTag(SdkBaseModel):
    key: Optional[str] = Field(default=UNSET, alias="Key")
    """The key for the tag. Tag keys are case sensitive. Every DAX cluster can only have one tag with the same key. If
    you try to add an existing tag (same key), the existing tag value will be updated to the new value."""

    value: Optional[str] = Field(default=UNSET, alias="Value")
    """The value of the tag. Tag values are case-sensitive and can be null."""


class DaxTagDict(TypedDict):
    key: NotRequired[str]
    value: NotRequired[str]
