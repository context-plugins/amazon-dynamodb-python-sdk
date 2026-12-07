from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class BillingModeAmazonDynamoDbExportsImportsApi(str, Enum):
    """The billing mode for provisioning the table created as part of the import operation."""

    PROVISIONED = "PROVISIONED"
    PAY_PER_REQUEST = "PAY_PER_REQUEST"

    __str__ = str.__str__


BillingModeAmazonDynamoDbExportsImportsApiOrStr: TypeAlias = Annotated[
    BillingModeAmazonDynamoDbExportsImportsApi | str, open_enum_validator(BillingModeAmazonDynamoDbExportsImportsApi)
]
