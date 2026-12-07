from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class GlobalTableBillingMode(str, Enum):
    """The billing mode of the global table. If GlobalTableBillingMode is not specified, the global table defaults to
    PROVISIONED capacity billing mode. PROVISIONED - We recommend using PROVISIONED for predictable workloads.
    PROVISIONED sets the billing mode to Provisioned capacity mode. PAY_PER_REQUEST - We recommend using PAY_PER_REQUEST
    for unpredictable workloads. PAY_PER_REQUEST sets the billing mode to On-demand capacity mode."""

    PROVISIONED = "PROVISIONED"
    PAY_PER_REQUEST = "PAY_PER_REQUEST"

    __str__ = str.__str__


GlobalTableBillingModeOrStr: TypeAlias = Annotated[
    GlobalTableBillingMode | str, open_enum_validator(GlobalTableBillingMode)
]
