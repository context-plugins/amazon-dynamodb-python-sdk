from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonDynamoDbStreamsKinesisApi(str, Enum):
    DYNAMO_DB_20120810_DESCRIBE_KINESIS_STREAMING_DESTINATION = "DynamoDB_20120810.DescribeKinesisStreamingDestination"

    __str__ = str.__str__


XAmzTargetAmazonDynamoDbStreamsKinesisApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonDynamoDbStreamsKinesisApi | str, open_enum_validator(XAmzTargetAmazonDynamoDbStreamsKinesisApi)
]
