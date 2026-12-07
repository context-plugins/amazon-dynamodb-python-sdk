from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ClusterAlreadyExistsFault(SdkBaseModel):
    message: Optional[str] = UNSET


class ClusterAlreadyExistsFaultDict(TypedDict):
    message: NotRequired[str]
