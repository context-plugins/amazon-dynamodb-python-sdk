from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SecurityGroupMembership(SdkBaseModel):
    security_group_identifier: Optional[str] = Field(default=UNSET, alias="SecurityGroupIdentifier")
    """The unique ID for this security group."""

    status: Optional[str] = Field(default=UNSET, alias="Status")
    """The status of this security group."""


class SecurityGroupMembershipDict(TypedDict):
    security_group_identifier: NotRequired[str]
    status: NotRequired[str]
