from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ApproximateCreationDateTimePrecision(str, Enum):
    """The precision of the Kinesis data stream timestamp. The values are either MILLISECOND or MICROSECOND."""

    MILLISECOND = "MILLISECOND"
    MICROSECOND = "MICROSECOND"

    __str__ = str.__str__


ApproximateCreationDateTimePrecisionOrStr: TypeAlias = Annotated[
    ApproximateCreationDateTimePrecision | str, open_enum_validator(ApproximateCreationDateTimePrecision)
]
