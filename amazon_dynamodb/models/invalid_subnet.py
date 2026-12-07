from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InvalidSubnet(SdkBaseModel):
    message: Optional[str] = UNSET


class InvalidSubnetDict(TypedDict):
    message: NotRequired[str]
