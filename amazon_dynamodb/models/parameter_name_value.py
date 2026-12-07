from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ParameterNameValue(SdkBaseModel):
    parameter_name: Optional[str] = Field(default=UNSET, alias="ParameterName")
    """The name of the parameter."""

    parameter_value: Optional[str] = Field(default=UNSET, alias="ParameterValue")
    """The value of the parameter."""


class ParameterNameValueDict(TypedDict):
    parameter_name: NotRequired[str]
    parameter_value: NotRequired[str]
