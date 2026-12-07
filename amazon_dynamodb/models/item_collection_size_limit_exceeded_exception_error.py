from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ItemCollectionSizeLimitExceededExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET
    """The total size of an item collection has exceeded the maximum limit of 10 gigabytes."""


class ItemCollectionSizeLimitExceededExceptionErrorDict(TypedDict):
    message: NotRequired[str]
