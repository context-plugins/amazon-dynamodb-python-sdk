from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ServiceLinkedRoleNotFoundFault(SdkBaseModel):
    message: Optional[str] = UNSET


class ServiceLinkedRoleNotFoundFaultDict(TypedDict):
    message: NotRequired[str]
