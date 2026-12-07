from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .parameter_group import ParameterGroup, ParameterGroupDict


class CreateParameterGroupResponse(SdkBaseModel):
    parameter_group: Optional[ParameterGroup] = Field(default=UNSET, alias="ParameterGroup")


class CreateParameterGroupResponseDict(TypedDict):
    parameter_group: NotRequired[ParameterGroupDict]
