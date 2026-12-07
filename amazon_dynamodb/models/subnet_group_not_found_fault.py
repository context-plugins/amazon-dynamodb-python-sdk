from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SubnetGroupNotFoundFault(SdkBaseModel):
    message: Optional[str] = UNSET


class SubnetGroupNotFoundFaultDict(TypedDict):
    message: NotRequired[str]
