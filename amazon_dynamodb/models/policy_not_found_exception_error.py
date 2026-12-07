from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PolicyNotFoundExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET


class PolicyNotFoundExceptionErrorDict(TypedDict):
    message: NotRequired[str]
