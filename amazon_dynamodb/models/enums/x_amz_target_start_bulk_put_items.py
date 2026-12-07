from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetStartBulkPutItems(str, Enum):
    DYNAMO_DB_20120810_START_BULK_PUT_ITEMS = "DynamoDB_20120810.StartBulkPutItems"

    __str__ = str.__str__


XAmzTargetStartBulkPutItemsOrStr: TypeAlias = Annotated[
    XAmzTargetStartBulkPutItems | str, open_enum_validator(XAmzTargetStartBulkPutItems)
]
