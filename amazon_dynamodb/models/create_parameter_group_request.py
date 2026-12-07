from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateParameterGroupRequest(SdkBaseModel):
    parameter_group_name: str = Field(alias="ParameterGroupName")
    """The name of the parameter group to apply to all of the clusters in this replication group."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description of the parameter group."""


class CreateParameterGroupRequestDict(TypedDict):
    parameter_group_name: str
    description: NotRequired[str]
