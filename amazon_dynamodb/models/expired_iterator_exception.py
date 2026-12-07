from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ExpiredIteratorException(SdkBaseModel):
    message: Optional[str] = UNSET
    """The provided iterator exceeds the maximum age allowed."""


class ExpiredIteratorExceptionDict(TypedDict):
    message: NotRequired[str]
