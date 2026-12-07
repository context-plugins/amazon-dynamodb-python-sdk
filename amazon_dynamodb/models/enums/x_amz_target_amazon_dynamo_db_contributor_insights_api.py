from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonDynamoDbContributorInsightsApi(str, Enum):
    DYNAMO_DB_20120810_DESCRIBE_CONTRIBUTOR_INSIGHTS = "DynamoDB_20120810.DescribeContributorInsights"

    __str__ = str.__str__


XAmzTargetAmazonDynamoDbContributorInsightsApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonDynamoDbContributorInsightsApi | str,
    open_enum_validator(XAmzTargetAmazonDynamoDbContributorInsightsApi),
]
