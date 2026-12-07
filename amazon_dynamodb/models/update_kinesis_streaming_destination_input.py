from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .update_kinesis_streaming_configuration import (
    UpdateKinesisStreamingConfiguration,
    UpdateKinesisStreamingConfigurationDict,
)


class UpdateKinesisStreamingDestinationInput(SdkBaseModel):
    table_name: str = Field(alias="TableName")
    """The table name for the Kinesis streaming destination input. You can also provide the ARN of the table in this
    parameter."""

    stream_arn: str = Field(alias="StreamArn")
    """The Amazon Resource Name (ARN) for the Kinesis stream input."""

    update_kinesis_streaming_configuration: Optional[UpdateKinesisStreamingConfiguration] = Field(
        default=UNSET, alias="UpdateKinesisStreamingConfiguration"
    )


class UpdateKinesisStreamingDestinationInputDict(TypedDict):
    table_name: str
    stream_arn: str
    update_kinesis_streaming_configuration: NotRequired[UpdateKinesisStreamingConfigurationDict]
