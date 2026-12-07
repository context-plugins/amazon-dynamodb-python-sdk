from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonDynamoDbGlobalTablesApi(str, Enum):
    DYNAMO_DB_20120810_CREATE_GLOBAL_TABLE = "DynamoDB_20120810.CreateGlobalTable"

    __str__ = str.__str__


XAmzTargetAmazonDynamoDbGlobalTablesApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonDynamoDbGlobalTablesApi | str, open_enum_validator(XAmzTargetAmazonDynamoDbGlobalTablesApi)
]
