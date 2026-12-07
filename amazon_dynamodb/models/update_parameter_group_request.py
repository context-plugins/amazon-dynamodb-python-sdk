from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .parameter_name_value import ParameterNameValue, ParameterNameValueDict


class UpdateParameterGroupRequest(SdkBaseModel):
    parameter_group_name: str = Field(alias="ParameterGroupName")
    """The name of the parameter group."""

    parameter_name_values: list[ParameterNameValue] = Field(alias="ParameterNameValues")
    """An array of name-value pairs for the parameters in the group. Each element in the array represents a single
    parameter. record-ttl-millis and query-ttl-millis are the only supported parameter names. For more details, see
    Configuring TTL Settings."""


class UpdateParameterGroupRequestDict(TypedDict):
    parameter_group_name: str
    parameter_name_values: list[ParameterNameValueDict]
