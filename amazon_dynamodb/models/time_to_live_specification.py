from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class TimeToLiveSpecification(SdkBaseModel):
    enabled: bool = Field(alias="Enabled")
    """Indicates whether TTL is to be enabled (true) or disabled (false) on the table."""

    attribute_name: str = Field(alias="AttributeName")
    """The name of the TTL attribute used to store the expiration time for items in the table."""


class TimeToLiveSpecificationDict(TypedDict):
    enabled: bool
    attribute_name: str
