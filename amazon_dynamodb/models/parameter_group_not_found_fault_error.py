from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ParameterGroupNotFoundFaultError(SdkBaseModel):
    message: Optional[str] = UNSET


class ParameterGroupNotFoundFaultErrorDict(TypedDict):
    message: NotRequired[str]
