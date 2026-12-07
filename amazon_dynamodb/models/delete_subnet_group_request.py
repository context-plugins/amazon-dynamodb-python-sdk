from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteSubnetGroupRequest(SdkBaseModel):
    subnet_group_name: str = Field(alias="SubnetGroupName")
    """The name of the subnet group to delete."""


class DeleteSubnetGroupRequestDict(TypedDict):
    subnet_group_name: str
