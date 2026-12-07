from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.source_type import SourceTypeOrStr


class DescribeEventsRequest(SdkBaseModel):
    source_name: Optional[str] = Field(default=UNSET, alias="SourceName")
    """The identifier of the event source for which events will be returned. If not specified, then all sources are
    included in the response."""

    source_type: Optional[SourceTypeOrStr] = Field(default=UNSET, alias="SourceType")
    """The event source to retrieve events for. If no value is specified, all events are returned."""

    start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="StartTime")
    """The beginning of the time interval to retrieve events for, specified in ISO 8601 format."""

    end_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="EndTime")
    """The end of the time interval for which to retrieve events, specified in ISO 8601 format."""

    duration: Optional[int] = Field(default=UNSET, alias="Duration")
    """The number of minutes' worth of events to retrieve."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of results to include in the response. If more results exist than the specified MaxResults
    value, a token is included in the response so that the remaining results can be retrieved. The value for MaxResults
    must be between 20 and 100."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """An optional token returned from a prior request. Use this token for pagination of results from this action. If
    this parameter is specified, the response includes only results beyond the token, up to the value specified by
    MaxResults."""


class DescribeEventsRequestDict(TypedDict):
    source_name: NotRequired[str]
    source_type: NotRequired[SourceTypeOrStr]
    start_time: NotRequired[RFC3339DateTime]
    end_time: NotRequired[RFC3339DateTime]
    duration: NotRequired[int]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
