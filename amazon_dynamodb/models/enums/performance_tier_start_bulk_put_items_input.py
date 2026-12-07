from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PerformanceTierStartBulkPutItemsInput(str, Enum):
    """The performance tier for the bulk operation. Valid values are STANDARD and ACCELERATED. If you don't specify a
    value, the operation uses STANDARD."""

    STANDARD = "STANDARD"
    ACCELERATED = "ACCELERATED"

    __str__ = str.__str__


PerformanceTierStartBulkPutItemsInputOrStr: TypeAlias = Annotated[
    PerformanceTierStartBulkPutItemsInput | str, open_enum_validator(PerformanceTierStartBulkPutItemsInput)
]
