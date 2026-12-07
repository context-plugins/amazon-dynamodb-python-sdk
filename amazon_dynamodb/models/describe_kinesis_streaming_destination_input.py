from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DescribeKinesisStreamingDestinationInput(SdkBaseModel):
    table_name: str = Field(alias="TableName")
    """The name of the table being described. You can also provide the Amazon Resource Name (ARN) of the table in this
    parameter."""


class DescribeKinesisStreamingDestinationInputDict(TypedDict):
    table_name: str
