from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListImports(str, Enum):
    DYNAMO_DB_20120810_LIST_IMPORTS = "DynamoDB_20120810.ListImports"

    __str__ = str.__str__


XAmzTargetListImportsOrStr: TypeAlias = Annotated[
    XAmzTargetListImports | str, open_enum_validator(XAmzTargetListImports)
]
