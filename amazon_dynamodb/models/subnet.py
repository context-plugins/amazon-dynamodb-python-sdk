from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.supported_network_type import SupportedNetworkTypeOrStr


class Subnet(SdkBaseModel):
    subnet_identifier: Optional[str] = Field(default=UNSET, alias="SubnetIdentifier")
    """The system-assigned identifier for the subnet."""

    subnet_availability_zone: Optional[str] = Field(default=UNSET, alias="SubnetAvailabilityZone")
    """The Availability Zone (AZ) for the subnet."""

    supported_network_types: Optional[list[SupportedNetworkTypeOrStr]] = Field(
        default=UNSET, alias="SupportedNetworkTypes"
    )
    """The network types supported by this subnet. Returns an array of strings that can include ipv4, ipv6, or both,
    indicating whether the subnet supports IPv4 only, IPv6 only, or dual-stack deployments."""


class SubnetDict(TypedDict):
    subnet_identifier: NotRequired[str]
    subnet_availability_zone: NotRequired[str]
    supported_network_types: NotRequired[list[SupportedNetworkTypeOrStr]]
