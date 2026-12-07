from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GlobalTableAlreadyExistsException(SdkBaseModel):
    message: Optional[str] = UNSET


class GlobalTableAlreadyExistsExceptionDict(TypedDict):
    message: NotRequired[str]
