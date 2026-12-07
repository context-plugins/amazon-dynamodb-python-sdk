from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.approximate_creation_date_time_precision_enable_kinesis_streaming_configuration import (
    ApproximateCreationDateTimePrecisionEnableKinesisStreamingConfigurationOrStr,
)


class EnableKinesisStreamingConfiguration(SdkBaseModel):
    approximate_creation_date_time_precision: Optional[
        ApproximateCreationDateTimePrecisionEnableKinesisStreamingConfigurationOrStr
    ] = Field(default=UNSET, alias="ApproximateCreationDateTimePrecision")
    """Toggle for the precision of Kinesis data stream timestamp. The values are either MILLISECOND or MICROSECOND."""


class EnableKinesisStreamingConfigurationDict(TypedDict):
    approximate_creation_date_time_precision: NotRequired[
        ApproximateCreationDateTimePrecisionEnableKinesisStreamingConfigurationOrStr
    ]
