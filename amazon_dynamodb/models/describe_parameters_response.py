from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .parameter import Parameter, ParameterDict


class DescribeParametersResponse(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """Provides an identifier to allow retrieval of paginated results."""

    parameters: Optional[list[Parameter]] = Field(default=UNSET, alias="Parameters")
    """A list of parameters within a parameter group. Each element in the list represents one parameter."""


class DescribeParametersResponseDict(TypedDict):
    next_token: NotRequired[str]
    parameters: NotRequired[list[ParameterDict]]
