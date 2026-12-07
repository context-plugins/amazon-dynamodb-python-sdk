from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PolicyNotFoundException(SdkBaseModel):
    message: Optional[str] = UNSET


class PolicyNotFoundExceptionDict(TypedDict):
    message: NotRequired[str]
