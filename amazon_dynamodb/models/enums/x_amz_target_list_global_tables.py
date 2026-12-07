from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListGlobalTables(str, Enum):
    DYNAMO_DB_20120810_LIST_GLOBAL_TABLES = "DynamoDB_20120810.ListGlobalTables"

    __str__ = str.__str__


XAmzTargetListGlobalTablesOrStr: TypeAlias = Annotated[
    XAmzTargetListGlobalTables | str, open_enum_validator(XAmzTargetListGlobalTables)
]
