from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DaxEndpoint(SdkBaseModel):
    address: Optional[str] = Field(default=UNSET, alias="Address")
    """The DNS hostname of the endpoint."""

    port: Optional[int] = Field(default=UNSET, alias="Port")
    """The port number that applications should use to connect to the endpoint."""

    url: Optional[str] = Field(default=UNSET, alias="URL")
    """The URL that applications should use to connect to the endpoint. The default ports are 8111 for the "dax"
    protocol and 9111 for the "daxs" protocol."""


class DaxEndpointDict(TypedDict):
    address: NotRequired[str]
    port: NotRequired[int]
    url: NotRequired[str]
