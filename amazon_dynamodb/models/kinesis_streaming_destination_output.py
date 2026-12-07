from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enable_kinesis_streaming_configuration import (
    EnableKinesisStreamingConfiguration,
    EnableKinesisStreamingConfigurationDict,
)
from .enums.destination_status_kinesis_streaming_destination_output import (
    DestinationStatusKinesisStreamingDestinationOutputOrStr,
)


class KinesisStreamingDestinationOutput(SdkBaseModel):
    table_name: Optional[str] = Field(default=UNSET, alias="TableName")
    """The name of the table being modified."""

    stream_arn: Optional[str] = Field(default=UNSET, alias="StreamArn")
    """The ARN for the specific Kinesis data stream."""

    destination_status: Optional[DestinationStatusKinesisStreamingDestinationOutputOrStr] = Field(
        default=UNSET, alias="DestinationStatus"
    )
    """The current status of the replication."""

    enable_kinesis_streaming_configuration: Optional[EnableKinesisStreamingConfiguration] = Field(
        default=UNSET, alias="EnableKinesisStreamingConfiguration"
    )


class KinesisStreamingDestinationOutputDict(TypedDict):
    table_name: NotRequired[str]
    stream_arn: NotRequired[str]
    destination_status: NotRequired[DestinationStatusKinesisStreamingDestinationOutputOrStr]
    enable_kinesis_streaming_configuration: NotRequired[EnableKinesisStreamingConfigurationDict]
