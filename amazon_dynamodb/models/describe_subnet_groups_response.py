from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .subnet_group import SubnetGroup, SubnetGroupDict


class DescribeSubnetGroupsResponse(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """Provides an identifier to allow retrieval of paginated results."""

    subnet_groups: Optional[list[SubnetGroup]] = Field(default=UNSET, alias="SubnetGroups")
    """An array of subnet groups. Each element in the array represents a single subnet group."""


class DescribeSubnetGroupsResponseDict(TypedDict):
    next_token: NotRequired[str]
    subnet_groups: NotRequired[list[SubnetGroupDict]]
