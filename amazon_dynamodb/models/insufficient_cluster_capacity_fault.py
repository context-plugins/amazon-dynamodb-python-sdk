from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InsufficientClusterCapacityFault(SdkBaseModel):
    message: Optional[str] = UNSET


class InsufficientClusterCapacityFaultDict(TypedDict):
    message: NotRequired[str]
