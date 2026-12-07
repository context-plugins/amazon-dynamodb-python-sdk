from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InternalServerErrorError(SdkBaseModel):
    message: Optional[str] = UNSET
    """The server encountered an internal error trying to fulfill the request."""


class InternalServerErrorErrorDict(TypedDict):
    message: NotRequired[str]
