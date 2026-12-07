from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ApproximateCreationDateTimePrecisionUpdateKinesisStreamingConfiguration(str, Enum):
    """Enables updating the precision of Kinesis data stream timestamp."""

    MILLISECOND = "MILLISECOND"
    MICROSECOND = "MICROSECOND"

    __str__ = str.__str__


ApproximateCreationDateTimePrecisionUpdateKinesisStreamingConfigurationOrStr: TypeAlias = Annotated[
    ApproximateCreationDateTimePrecisionUpdateKinesisStreamingConfiguration | str,
    open_enum_validator(ApproximateCreationDateTimePrecisionUpdateKinesisStreamingConfiguration),
]
