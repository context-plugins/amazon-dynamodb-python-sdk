from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SubnetGroupNotFoundFaultError(SdkBaseModel):
    message: Optional[str] = UNSET


class SubnetGroupNotFoundFaultErrorDict(TypedDict):
    message: NotRequired[str]
