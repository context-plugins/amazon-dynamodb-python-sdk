from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ContinuousBackupsUnavailableExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET


class ContinuousBackupsUnavailableExceptionErrorDict(TypedDict):
    message: NotRequired[str]
