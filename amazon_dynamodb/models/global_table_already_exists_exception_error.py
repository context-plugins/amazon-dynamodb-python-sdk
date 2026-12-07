from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GlobalTableAlreadyExistsExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET


class GlobalTableAlreadyExistsExceptionErrorDict(TypedDict):
    message: NotRequired[str]
