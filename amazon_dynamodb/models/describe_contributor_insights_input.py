from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DescribeContributorInsightsInput(SdkBaseModel):
    table_name: str = Field(alias="TableName")
    """The name of the table to describe. You can also provide the Amazon Resource Name (ARN) of the table in this
    parameter."""

    index_name: Optional[str] = Field(default=UNSET, alias="IndexName")
    """The name of the global secondary index to describe, if applicable."""


class DescribeContributorInsightsInputDict(TypedDict):
    table_name: str
    index_name: NotRequired[str]
