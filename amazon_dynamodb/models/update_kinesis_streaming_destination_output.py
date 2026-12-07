from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.destination_status_update_kinesis_streaming_destination_output import (
    DestinationStatusUpdateKinesisStreamingDestinationOutputOrStr,
)
from .update_kinesis_streaming_configuration import (
    UpdateKinesisStreamingConfiguration,
    UpdateKinesisStreamingConfigurationDict,
)


class UpdateKinesisStreamingDestinationOutput(SdkBaseModel):
    table_name: Optional[str] = Field(default=UNSET, alias="TableName")
    """The table name for the Kinesis streaming destination output."""

    stream_arn: Optional[str] = Field(default=UNSET, alias="StreamArn")
    """The ARN for the Kinesis stream input."""

    destination_status: Optional[DestinationStatusUpdateKinesisStreamingDestinationOutputOrStr] = Field(
        default=UNSET, alias="DestinationStatus"
    )
    """The status of the attempt to update the Kinesis streaming destination output."""

    update_kinesis_streaming_configuration: Optional[UpdateKinesisStreamingConfiguration] = Field(
        default=UNSET, alias="UpdateKinesisStreamingConfiguration"
    )


class UpdateKinesisStreamingDestinationOutputDict(TypedDict):
    table_name: NotRequired[str]
    stream_arn: NotRequired[str]
    destination_status: NotRequired[DestinationStatusUpdateKinesisStreamingDestinationOutputOrStr]
    update_kinesis_streaming_configuration: NotRequired[UpdateKinesisStreamingConfigurationDict]
