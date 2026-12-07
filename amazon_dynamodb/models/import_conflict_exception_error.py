from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ImportConflictExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET


class ImportConflictExceptionErrorDict(TypedDict):
    message: NotRequired[str]
