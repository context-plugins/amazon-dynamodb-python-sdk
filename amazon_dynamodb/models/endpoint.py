from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class Endpoint(SdkBaseModel):
    address: str = Field(alias="Address")
    """IP address of the endpoint."""

    cache_period_in_minutes: int = Field(alias="CachePeriodInMinutes")
    """Endpoint cache time to live (TTL) value."""


class EndpointDict(TypedDict):
    address: str
    cache_period_in_minutes: int
