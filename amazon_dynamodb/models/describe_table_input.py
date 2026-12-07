from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DescribeTableInput(SdkBaseModel):
    table_name: str = Field(alias="TableName")
    """The name of the table to describe. You can also provide the Amazon Resource Name (ARN) of the table in this
    parameter."""


class DescribeTableInputDict(TypedDict):
    table_name: str
