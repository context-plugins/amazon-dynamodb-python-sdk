from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class BackupNotFoundException(SdkBaseModel):
    message: Optional[str] = UNSET


class BackupNotFoundExceptionDict(TypedDict):
    message: NotRequired[str]
