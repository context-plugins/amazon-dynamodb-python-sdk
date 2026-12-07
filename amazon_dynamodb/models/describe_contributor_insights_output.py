from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.contributor_insights_mode_describe_contributor_insights_output import (
    ContributorInsightsModeDescribeContributorInsightsOutputOrStr,
)
from .enums.contributor_insights_status_describe_contributor_insights_output import (
    ContributorInsightsStatusDescribeContributorInsightsOutputOrStr,
)
from .failure_exception import FailureException, FailureExceptionDict


class DescribeContributorInsightsOutput(SdkBaseModel):
    table_name: Optional[str] = Field(default=UNSET, alias="TableName")
    """The name of the table being described."""

    index_name: Optional[str] = Field(default=UNSET, alias="IndexName")
    """The name of the global secondary index being described."""

    contributor_insights_rule_list: Optional[list[str]] = Field(default=UNSET, alias="ContributorInsightsRuleList")
    """List of names of the associated contributor insights rules."""

    contributor_insights_status: Optional[ContributorInsightsStatusDescribeContributorInsightsOutputOrStr] = Field(
        default=UNSET, alias="ContributorInsightsStatus"
    )
    """Current status of contributor insights."""

    last_update_date_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastUpdateDateTime")
    """Timestamp of the last time the status was changed."""

    failure_exception: Optional[FailureException] = Field(default=UNSET, alias="FailureException")
    contributor_insights_mode: Optional[ContributorInsightsModeDescribeContributorInsightsOutputOrStr] = Field(
        default=UNSET, alias="ContributorInsightsMode"
    )
    """The mode of CloudWatch Contributor Insights for DynamoDB that determines which events are emitted. Can be set to
    track all access and throttled events or throttled events only."""


class DescribeContributorInsightsOutputDict(TypedDict):
    table_name: NotRequired[str]
    index_name: NotRequired[str]
    contributor_insights_rule_list: NotRequired[list[str]]
    contributor_insights_status: NotRequired[ContributorInsightsStatusDescribeContributorInsightsOutputOrStr]
    last_update_date_time: NotRequired[RFC3339DateTime]
    failure_exception: NotRequired[FailureExceptionDict]
    contributor_insights_mode: NotRequired[ContributorInsightsModeDescribeContributorInsightsOutputOrStr]
