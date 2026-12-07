from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ReturnConsumedCapacityExecuteTransactionInput(str, Enum):
    """Determines the level of detail about either provisioned or on-demand throughput consumption that is returned in
    the response. For more information, see TransactGetItems and TransactWriteItems."""

    INDEXES = "INDEXES"
    TOTAL = "TOTAL"
    NONE = "NONE"

    __str__ = str.__str__


ReturnConsumedCapacityExecuteTransactionInputOrStr: TypeAlias = Annotated[
    ReturnConsumedCapacityExecuteTransactionInput | str,
    open_enum_validator(ReturnConsumedCapacityExecuteTransactionInput),
]
