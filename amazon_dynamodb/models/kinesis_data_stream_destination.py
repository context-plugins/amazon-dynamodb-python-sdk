from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.approximate_creation_date_time_precision import ApproximateCreationDateTimePrecisionOrStr
from .enums.destination_status import DestinationStatusOrStr


class KinesisDataStreamDestination(SdkBaseModel):
    stream_arn: Optional[str] = Field(default=UNSET, alias="StreamArn")
    """The ARN for a specific Kinesis data stream."""

    destination_status: Optional[DestinationStatusOrStr] = Field(default=UNSET, alias="DestinationStatus")
    """The current status of replication."""

    destination_status_description: Optional[str] = Field(default=UNSET, alias="DestinationStatusDescription")
    """The human-readable string that corresponds to the replica status."""

    approximate_creation_date_time_precision: Optional[ApproximateCreationDateTimePrecisionOrStr] = Field(
        default=UNSET, alias="ApproximateCreationDateTimePrecision"
    )
    """The precision of the Kinesis data stream timestamp. The values are either MILLISECOND or MICROSECOND."""


class KinesisDataStreamDestinationDict(TypedDict):
    stream_arn: NotRequired[str]
    destination_status: NotRequired[DestinationStatusOrStr]
    destination_status_description: NotRequired[str]
    approximate_creation_date_time_precision: NotRequired[ApproximateCreationDateTimePrecisionOrStr]
