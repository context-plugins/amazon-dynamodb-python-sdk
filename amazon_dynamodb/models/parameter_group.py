from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ParameterGroup(SdkBaseModel):
    parameter_group_name: Optional[str] = Field(default=UNSET, alias="ParameterGroupName")
    """The name of the parameter group."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description of the parameter group."""


class ParameterGroupDict(TypedDict):
    parameter_group_name: NotRequired[str]
    description: NotRequired[str]
