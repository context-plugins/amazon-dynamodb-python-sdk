from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SupportedNetworkType(str, Enum):
    IPV4 = "ipv4"
    IPV6 = "ipv6"
    DUAL_STACK = "dual_stack"

    __str__ = str.__str__


SupportedNetworkTypeOrStr: TypeAlias = Annotated[SupportedNetworkType | str, open_enum_validator(SupportedNetworkType)]
