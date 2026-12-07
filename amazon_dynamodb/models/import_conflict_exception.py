from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ImportConflictException(SdkBaseModel):
    message: Optional[str] = UNSET


class ImportConflictExceptionDict(TypedDict):
    message: NotRequired[str]
