from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ImportNotFoundExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET


class ImportNotFoundExceptionErrorDict(TypedDict):
    message: NotRequired[str]
