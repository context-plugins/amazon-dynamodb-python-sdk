from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .kinesis_data_stream_destination import KinesisDataStreamDestination, KinesisDataStreamDestinationDict


class DescribeKinesisStreamingDestinationOutput(SdkBaseModel):
    table_name: Optional[str] = Field(default=UNSET, alias="TableName")
    """The name of the table being described."""

    kinesis_data_stream_destinations: Optional[list[KinesisDataStreamDestination]] = Field(
        default=UNSET, alias="KinesisDataStreamDestinations"
    )
    """The list of replica structures for the table being described."""


class DescribeKinesisStreamingDestinationOutputDict(TypedDict):
    table_name: NotRequired[str]
    kinesis_data_stream_destinations: NotRequired[list[KinesisDataStreamDestinationDict]]
