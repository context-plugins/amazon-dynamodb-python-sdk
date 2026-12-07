from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .parameter_group import ParameterGroup, ParameterGroupDict


class DescribeParameterGroupsResponse(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """Provides an identifier to allow retrieval of paginated results."""

    parameter_groups: Optional[list[ParameterGroup]] = Field(default=UNSET, alias="ParameterGroups")
    """An array of parameter groups. Each element in the array represents one parameter group."""


class DescribeParameterGroupsResponseDict(TypedDict):
    next_token: NotRequired[str]
    parameter_groups: NotRequired[list[ParameterGroupDict]]
