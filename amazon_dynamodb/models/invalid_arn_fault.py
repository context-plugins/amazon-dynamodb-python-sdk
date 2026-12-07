from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InvalidArnFault(SdkBaseModel):
    message: Optional[str] = UNSET


class InvalidArnFaultDict(TypedDict):
    message: NotRequired[str]
