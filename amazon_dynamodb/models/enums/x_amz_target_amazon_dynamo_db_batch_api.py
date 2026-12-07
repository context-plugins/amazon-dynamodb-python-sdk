from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonDynamoDbBatchApi(str, Enum):
    DYNAMO_DB_20120810_BATCH_EXECUTE_STATEMENT = "DynamoDB_20120810.BatchExecuteStatement"

    __str__ = str.__str__


XAmzTargetAmazonDynamoDbBatchApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonDynamoDbBatchApi | str, open_enum_validator(XAmzTargetAmazonDynamoDbBatchApi)
]
