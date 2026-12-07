from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ReturnConsumedCapacityTransactGetItemsInput(str, Enum):
    """A value of TOTAL causes consumed capacity information to be returned, and a value of NONE prevents that
    information from being returned. No other value is valid."""

    INDEXES = "INDEXES"
    TOTAL = "TOTAL"
    NONE = "NONE"

    __str__ = str.__str__


ReturnConsumedCapacityTransactGetItemsInputOrStr: TypeAlias = Annotated[
    ReturnConsumedCapacityTransactGetItemsInput | str, open_enum_validator(ReturnConsumedCapacityTransactGetItemsInput)
]
