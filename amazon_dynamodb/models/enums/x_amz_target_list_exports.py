from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListExports(str, Enum):
    DYNAMO_DB_20120810_LIST_EXPORTS = "DynamoDB_20120810.ListExports"

    __str__ = str.__str__


XAmzTargetListExportsOrStr: TypeAlias = Annotated[
    XAmzTargetListExports | str, open_enum_validator(XAmzTargetListExports)
]
