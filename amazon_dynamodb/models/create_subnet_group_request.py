from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateSubnetGroupRequest(SdkBaseModel):
    subnet_group_name: str = Field(alias="SubnetGroupName")
    """A name for the subnet group. This value is stored as a lowercase string."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description for the subnet group"""

    subnet_ids: list[str] = Field(alias="SubnetIds")
    """A list of VPC subnet IDs for the subnet group."""


class CreateSubnetGroupRequestDict(TypedDict):
    subnet_group_name: str
    description: NotRequired[str]
    subnet_ids: list[str]
