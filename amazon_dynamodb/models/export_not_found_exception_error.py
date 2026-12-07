from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ExportNotFoundExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET


class ExportNotFoundExceptionErrorDict(TypedDict):
    message: NotRequired[str]
