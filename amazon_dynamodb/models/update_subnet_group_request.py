from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UpdateSubnetGroupRequest(SdkBaseModel):
    subnet_group_name: str = Field(alias="SubnetGroupName")
    """The name of the subnet group."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description of the subnet group."""

    subnet_ids: Optional[list[str]] = Field(default=UNSET, alias="SubnetIds")
    """A list of subnet IDs in the subnet group."""


class UpdateSubnetGroupRequestDict(TypedDict):
    subnet_group_name: str
    description: NotRequired[str]
    subnet_ids: NotRequired[list[str]]
