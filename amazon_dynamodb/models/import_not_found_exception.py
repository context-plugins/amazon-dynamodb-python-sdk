from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ImportNotFoundException(SdkBaseModel):
    message: Optional[str] = UNSET


class ImportNotFoundExceptionDict(TypedDict):
    message: NotRequired[str]
