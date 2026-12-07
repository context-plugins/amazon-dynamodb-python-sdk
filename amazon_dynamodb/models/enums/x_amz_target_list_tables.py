from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListTables(str, Enum):
    DYNAMO_DB_20120810_LIST_TABLES = "DynamoDB_20120810.ListTables"

    __str__ = str.__str__


XAmzTargetListTablesOrStr: TypeAlias = Annotated[XAmzTargetListTables | str, open_enum_validator(XAmzTargetListTables)]
