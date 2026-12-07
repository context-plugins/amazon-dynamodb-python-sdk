from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enable_kinesis_streaming_configuration import (
    EnableKinesisStreamingConfiguration,
    EnableKinesisStreamingConfigurationDict,
)


class KinesisStreamingDestinationInput(SdkBaseModel):
    table_name: str = Field(alias="TableName")
    """The name of the DynamoDB table. You can also provide the Amazon Resource Name (ARN) of the table in this
    parameter."""

    stream_arn: str = Field(alias="StreamArn")
    """The ARN for a Kinesis data stream."""

    enable_kinesis_streaming_configuration: Optional[EnableKinesisStreamingConfiguration] = Field(
        default=UNSET, alias="EnableKinesisStreamingConfiguration"
    )


class KinesisStreamingDestinationInputDict(TypedDict):
    table_name: str
    stream_arn: str
    enable_kinesis_streaming_configuration: NotRequired[EnableKinesisStreamingConfigurationDict]
