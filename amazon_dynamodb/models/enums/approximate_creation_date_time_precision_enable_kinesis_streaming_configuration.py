from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ApproximateCreationDateTimePrecisionEnableKinesisStreamingConfiguration(str, Enum):
    """Toggle for the precision of Kinesis data stream timestamp. The values are either MILLISECOND or MICROSECOND."""

    MILLISECOND = "MILLISECOND"
    MICROSECOND = "MICROSECOND"

    __str__ = str.__str__


ApproximateCreationDateTimePrecisionEnableKinesisStreamingConfigurationOrStr: TypeAlias = Annotated[
    ApproximateCreationDateTimePrecisionEnableKinesisStreamingConfiguration | str,
    open_enum_validator(ApproximateCreationDateTimePrecisionEnableKinesisStreamingConfiguration),
]
