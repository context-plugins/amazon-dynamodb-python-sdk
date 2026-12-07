from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DescribeParametersRequest(SdkBaseModel):
    parameter_group_name: str = Field(alias="ParameterGroupName")
    """The name of the parameter group."""

    source: Optional[str] = Field(default=UNSET, alias="Source")
    """How the parameter is defined. For example, system denotes a system-defined parameter."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of results to include in the response. If more results exist than the specified MaxResults
    value, a token is included in the response so that the remaining results can be retrieved. The value for MaxResults
    must be between 20 and 100."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """An optional token returned from a prior request. Use this token for pagination of results from this action. If
    this parameter is specified, the response includes only results beyond the token, up to the value specified by
    MaxResults."""


class DescribeParametersRequestDict(TypedDict):
    parameter_group_name: str
    source: NotRequired[str]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
