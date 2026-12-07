from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ReturnConsumedCapacityTransactWriteItemsInput(str, Enum):
    INDEXES = "INDEXES"
    TOTAL = "TOTAL"
    NONE = "NONE"

    __str__ = str.__str__


ReturnConsumedCapacityTransactWriteItemsInputOrStr: TypeAlias = Annotated[
    ReturnConsumedCapacityTransactWriteItemsInput | str,
    open_enum_validator(ReturnConsumedCapacityTransactWriteItemsInput),
]
