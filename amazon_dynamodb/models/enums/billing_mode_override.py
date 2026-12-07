from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class BillingModeOverride(str, Enum):
    """The billing mode of the restored table."""

    PROVISIONED = "PROVISIONED"
    PAY_PER_REQUEST = "PAY_PER_REQUEST"

    __str__ = str.__str__


BillingModeOverrideOrStr: TypeAlias = Annotated[BillingModeOverride | str, open_enum_validator(BillingModeOverride)]
