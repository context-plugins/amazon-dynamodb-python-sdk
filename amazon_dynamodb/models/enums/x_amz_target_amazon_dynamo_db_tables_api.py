from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonDynamoDbTablesApi(str, Enum):
    DYNAMO_DB_20120810_CREATE_TABLE = "DynamoDB_20120810.CreateTable"

    __str__ = str.__str__


XAmzTargetAmazonDynamoDbTablesApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonDynamoDbTablesApi | str, open_enum_validator(XAmzTargetAmazonDynamoDbTablesApi)
]
