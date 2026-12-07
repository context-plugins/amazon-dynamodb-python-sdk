from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .endpoint import Endpoint, EndpointDict


class DescribeEndpointsResponse(SdkBaseModel):
    endpoints: list[Endpoint] = Field(alias="Endpoints")
    """List of endpoints."""


class DescribeEndpointsResponseDict(TypedDict):
    endpoints: list[EndpointDict]
