from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class BackupInUseException(SdkBaseModel):
    message: Optional[str] = UNSET


class BackupInUseExceptionDict(TypedDict):
    message: NotRequired[str]
