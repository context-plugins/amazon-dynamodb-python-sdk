from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class BillingMode(str, Enum):
    """Controls how you are charged for read and write throughput and how you manage capacity. This setting can be
    changed later. PROVISIONED - Sets the read/write capacity mode to PROVISIONED. We recommend using PROVISIONED for
    predictable workloads. PAY_PER_REQUEST - Sets the read/write capacity mode to PAY_PER_REQUEST. We recommend using
    PAY_PER_REQUEST for unpredictable workloads."""

    PROVISIONED = "PROVISIONED"
    PAY_PER_REQUEST = "PAY_PER_REQUEST"

    __str__ = str.__str__


BillingModeOrStr: TypeAlias = Annotated[BillingMode | str, open_enum_validator(BillingMode)]
