from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ClusterAlreadyExistsFaultError(SdkBaseModel):
    message: Optional[str] = UNSET


class ClusterAlreadyExistsFaultErrorDict(TypedDict):
    message: NotRequired[str]
