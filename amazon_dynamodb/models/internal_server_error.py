from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InternalServerError(SdkBaseModel):
    message: Optional[str] = UNSET
    """The server encountered an internal error trying to fulfill the request."""


class InternalServerErrorDict(TypedDict):
    message: NotRequired[str]
