from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class BackupInUseExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET


class BackupInUseExceptionErrorDict(TypedDict):
    message: NotRequired[str]
