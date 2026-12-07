from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ContinuousBackupsUnavailableException(SdkBaseModel):
    message: Optional[str] = UNSET


class ContinuousBackupsUnavailableExceptionDict(TypedDict):
    message: NotRequired[str]
