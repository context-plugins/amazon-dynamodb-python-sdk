from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InvalidSubnetError(SdkBaseModel):
    message: Optional[str] = UNSET


class InvalidSubnetErrorDict(TypedDict):
    message: NotRequired[str]
