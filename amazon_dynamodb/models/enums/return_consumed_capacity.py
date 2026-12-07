from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ReturnConsumedCapacity(str, Enum):
    INDEXES = "INDEXES"
    TOTAL = "TOTAL"
    NONE = "NONE"

    __str__ = str.__str__


ReturnConsumedCapacityOrStr: TypeAlias = Annotated[
    ReturnConsumedCapacity | str, open_enum_validator(ReturnConsumedCapacity)
]
