from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InvalidClusterStateFault(SdkBaseModel):
    message: Optional[str] = UNSET


class InvalidClusterStateFaultDict(TypedDict):
    message: NotRequired[str]
