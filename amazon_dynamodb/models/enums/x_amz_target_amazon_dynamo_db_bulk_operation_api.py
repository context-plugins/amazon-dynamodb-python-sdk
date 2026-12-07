from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonDynamoDbBulkOperationApi(str, Enum):
    DYNAMO_DB_20120810_CANCEL_BULK_OPERATION = "DynamoDB_20120810.CancelBulkOperation"

    __str__ = str.__str__


XAmzTargetAmazonDynamoDbBulkOperationApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonDynamoDbBulkOperationApi | str, open_enum_validator(XAmzTargetAmazonDynamoDbBulkOperationApi)
]
