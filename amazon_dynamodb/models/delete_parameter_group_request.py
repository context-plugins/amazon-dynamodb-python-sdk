from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteParameterGroupRequest(SdkBaseModel):
    parameter_group_name: str = Field(alias="ParameterGroupName")
    """The name of the parameter group to delete."""


class DeleteParameterGroupRequestDict(TypedDict):
    parameter_group_name: str
