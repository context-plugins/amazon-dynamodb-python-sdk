from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetExecuteTransaction(str, Enum):
    DYNAMO_DB_20120810_EXECUTE_TRANSACTION = "DynamoDB_20120810.ExecuteTransaction"

    __str__ = str.__str__


XAmzTargetExecuteTransactionOrStr: TypeAlias = Annotated[
    XAmzTargetExecuteTransaction | str, open_enum_validator(XAmzTargetExecuteTransaction)
]
