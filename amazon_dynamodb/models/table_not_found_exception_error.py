from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TableNotFoundExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET


class TableNotFoundExceptionErrorDict(TypedDict):
    message: NotRequired[str]
