from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ClusterNotFoundFaultError(SdkBaseModel):
    message: Optional[str] = UNSET


class ClusterNotFoundFaultErrorDict(TypedDict):
    message: NotRequired[str]
