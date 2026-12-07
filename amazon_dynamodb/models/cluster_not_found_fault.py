from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ClusterNotFoundFault(SdkBaseModel):
    message: Optional[str] = UNSET


class ClusterNotFoundFaultDict(TypedDict):
    message: NotRequired[str]
