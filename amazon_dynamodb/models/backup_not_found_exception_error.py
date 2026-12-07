from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class BackupNotFoundExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET


class BackupNotFoundExceptionErrorDict(TypedDict):
    message: NotRequired[str]
