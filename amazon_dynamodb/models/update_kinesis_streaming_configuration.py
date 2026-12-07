from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.approximate_creation_date_time_precision_update_kinesis_streaming_configuration import (
    ApproximateCreationDateTimePrecisionUpdateKinesisStreamingConfigurationOrStr,
)


class UpdateKinesisStreamingConfiguration(SdkBaseModel):
    approximate_creation_date_time_precision: Optional[
        ApproximateCreationDateTimePrecisionUpdateKinesisStreamingConfigurationOrStr
    ] = Field(default=UNSET, alias="ApproximateCreationDateTimePrecision")
    """Enables updating the precision of Kinesis data stream timestamp."""


class UpdateKinesisStreamingConfigurationDict(TypedDict):
    approximate_creation_date_time_precision: NotRequired[
        ApproximateCreationDateTimePrecisionUpdateKinesisStreamingConfigurationOrStr
    ]
