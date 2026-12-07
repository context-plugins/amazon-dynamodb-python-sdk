from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateContributorInsights(str, Enum):
    DYNAMO_DB_20120810_UPDATE_CONTRIBUTOR_INSIGHTS = "DynamoDB_20120810.UpdateContributorInsights"

    __str__ = str.__str__


XAmzTargetUpdateContributorInsightsOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateContributorInsights | str, open_enum_validator(XAmzTargetUpdateContributorInsights)
]
