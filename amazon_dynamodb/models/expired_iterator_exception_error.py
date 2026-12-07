from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ExpiredIteratorExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET
    """The provided iterator exceeds the maximum age allowed."""


class ExpiredIteratorExceptionErrorDict(TypedDict):
    message: NotRequired[str]
