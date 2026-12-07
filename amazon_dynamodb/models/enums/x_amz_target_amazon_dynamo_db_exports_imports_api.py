from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonDynamoDbExportsImportsApi(str, Enum):
    DYNAMO_DB_20120810_EXPORT_TABLE_TO_POINT_IN_TIME = "DynamoDB_20120810.ExportTableToPointInTime"

    __str__ = str.__str__


XAmzTargetAmazonDynamoDbExportsImportsApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonDynamoDbExportsImportsApi | str, open_enum_validator(XAmzTargetAmazonDynamoDbExportsImportsApi)
]
