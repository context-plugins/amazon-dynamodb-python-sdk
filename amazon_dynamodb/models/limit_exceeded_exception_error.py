from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LimitExceededExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET
    """Too many operations for a given subscriber."""


class LimitExceededExceptionErrorDict(TypedDict):
    message: NotRequired[str]
