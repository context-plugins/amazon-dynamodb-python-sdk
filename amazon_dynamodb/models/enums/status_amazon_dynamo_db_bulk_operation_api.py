from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAmazonDynamoDbBulkOperationApi(str, Enum):
    """The current state of server-side encryption: ENABLING - Server-side encryption is being enabled. ENABLED -
    Server-side encryption is enabled. DISABLING - Server-side encryption is being disabled. DISABLED - Server-side
    encryption is disabled."""

    ENABLING = "ENABLING"
    ENABLED = "ENABLED"
    DISABLING = "DISABLING"
    DISABLED = "DISABLED"

    __str__ = str.__str__


StatusAmazonDynamoDbBulkOperationApiOrStr: TypeAlias = Annotated[
    StatusAmazonDynamoDbBulkOperationApi | str, open_enum_validator(StatusAmazonDynamoDbBulkOperationApi)
]
