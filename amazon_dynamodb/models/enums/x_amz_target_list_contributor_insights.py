from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListContributorInsights(str, Enum):
    DYNAMO_DB_20120810_LIST_CONTRIBUTOR_INSIGHTS = "DynamoDB_20120810.ListContributorInsights"

    __str__ = str.__str__


XAmzTargetListContributorInsightsOrStr: TypeAlias = Annotated[
    XAmzTargetListContributorInsights | str, open_enum_validator(XAmzTargetListContributorInsights)
]
