from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonDynamoDbQueriesApi(str, Enum):
    DYNAMO_DB_20120810_EXECUTE_STATEMENT = "DynamoDB_20120810.ExecuteStatement"

    __str__ = str.__str__


XAmzTargetAmazonDynamoDbQueriesApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonDynamoDbQueriesApi | str, open_enum_validator(XAmzTargetAmazonDynamoDbQueriesApi)
]
