from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonDynamoDbTtlApi(str, Enum):
    DYNAMO_DB_20120810_DESCRIBE_TIME_TO_LIVE = "DynamoDB_20120810.DescribeTimeToLive"

    __str__ = str.__str__


XAmzTargetAmazonDynamoDbTtlApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonDynamoDbTtlApi | str, open_enum_validator(XAmzTargetAmazonDynamoDbTtlApi)
]
