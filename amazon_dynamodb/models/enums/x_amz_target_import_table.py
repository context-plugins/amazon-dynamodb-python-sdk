from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetImportTable(str, Enum):
    DYNAMO_DB_20120810_IMPORT_TABLE = "DynamoDB_20120810.ImportTable"

    __str__ = str.__str__


XAmzTargetImportTableOrStr: TypeAlias = Annotated[
    XAmzTargetImportTable | str, open_enum_validator(XAmzTargetImportTable)
]
