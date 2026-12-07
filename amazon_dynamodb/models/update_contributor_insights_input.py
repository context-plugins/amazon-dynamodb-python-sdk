from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.contributor_insights_action import ContributorInsightsActionOrStr
from .enums.contributor_insights_mode_update_contributor_insights_input import (
    ContributorInsightsModeUpdateContributorInsightsInputOrStr,
)


class UpdateContributorInsightsInput(SdkBaseModel):
    table_name: str = Field(alias="TableName")
    """The name of the table. You can also provide the Amazon Resource Name (ARN) of the table in this parameter."""

    index_name: Optional[str] = Field(default=UNSET, alias="IndexName")
    """The global secondary index name, if applicable."""

    contributor_insights_action: ContributorInsightsActionOrStr = Field(alias="ContributorInsightsAction")
    """Represents the contributor insights action."""

    contributor_insights_mode: Optional[ContributorInsightsModeUpdateContributorInsightsInputOrStr] = Field(
        default=UNSET, alias="ContributorInsightsMode"
    )
    """Specifies whether to track all access and throttled events or throttled events only for the DynamoDB table or
    index."""


class UpdateContributorInsightsInputDict(TypedDict):
    table_name: str
    index_name: NotRequired[str]
    contributor_insights_action: ContributorInsightsActionOrStr
    contributor_insights_mode: NotRequired[ContributorInsightsModeUpdateContributorInsightsInputOrStr]
