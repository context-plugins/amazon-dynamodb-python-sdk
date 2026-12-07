from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class NetworkTypeCreateClusterRequest(str, Enum):
    """Specifies the IP protocol(s) the cluster uses for network communications. Values are: ipv4 - The cluster is
    accessible only through IPv4 addresses ipv6 - The cluster is accessible only through IPv6 addresses dual_stack - The
    cluster is accessible through both IPv4 and IPv6 addresses. If no explicit NetworkType is provided, the network type
    is derived based on the subnet group's configuration."""

    IPV4 = "ipv4"
    IPV6 = "ipv6"
    DUAL_STACK = "dual_stack"

    __str__ = str.__str__


NetworkTypeCreateClusterRequestOrStr: TypeAlias = Annotated[
    NetworkTypeCreateClusterRequest | str, open_enum_validator(NetworkTypeCreateClusterRequest)
]
