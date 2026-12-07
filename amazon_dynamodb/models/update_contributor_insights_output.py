from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.contributor_insights_mode_update_contributor_insights_output import (
    ContributorInsightsModeUpdateContributorInsightsOutputOrStr,
)
from .enums.contributor_insights_status_update_contributor_insights_output import (
    ContributorInsightsStatusUpdateContributorInsightsOutputOrStr,
)


class UpdateContributorInsightsOutput(SdkBaseModel):
    table_name: Optional[str] = Field(default=UNSET, alias="TableName")
    """The name of the table."""

    index_name: Optional[str] = Field(default=UNSET, alias="IndexName")
    """The name of the global secondary index, if applicable."""

    contributor_insights_status: Optional[ContributorInsightsStatusUpdateContributorInsightsOutputOrStr] = Field(
        default=UNSET, alias="ContributorInsightsStatus"
    )
    """The status of contributor insights"""

    contributor_insights_mode: Optional[ContributorInsightsModeUpdateContributorInsightsOutputOrStr] = Field(
        default=UNSET, alias="ContributorInsightsMode"
    )
    """The updated mode of CloudWatch Contributor Insights that determines whether to monitor all access and throttled
    events or to track throttled events exclusively."""


class UpdateContributorInsightsOutputDict(TypedDict):
    table_name: NotRequired[str]
    index_name: NotRequired[str]
    contributor_insights_status: NotRequired[ContributorInsightsStatusUpdateContributorInsightsOutputOrStr]
    contributor_insights_mode: NotRequired[ContributorInsightsModeUpdateContributorInsightsOutputOrStr]
