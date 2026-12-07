from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ExportConflictException(SdkBaseModel):
    message: Optional[str] = UNSET


class ExportConflictExceptionDict(TypedDict):
    message: NotRequired[str]
