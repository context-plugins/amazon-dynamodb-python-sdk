from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StreamViewTypeAmazonDynamoDbOperationsApi(str, Enum):
    """Indicates the format of the records within this stream: KEYS_ONLY - only the key attributes of items that were
    modified in the DynamoDB table. NEW_IMAGE - entire items from the table, as they appeared after they were modified.
    OLD_IMAGE - entire items from the table, as they appeared before they were modified. NEW_AND_OLD_IMAGES - both the
    new and the old images of the items from the table."""

    NEW_IMAGE = "NEW_IMAGE"
    OLD_IMAGE = "OLD_IMAGE"
    NEW_AND_OLD_IMAGES = "NEW_AND_OLD_IMAGES"
    KEYS_ONLY = "KEYS_ONLY"

    __str__ = str.__str__


StreamViewTypeAmazonDynamoDbOperationsApiOrStr: TypeAlias = Annotated[
    StreamViewTypeAmazonDynamoDbOperationsApi | str, open_enum_validator(StreamViewTypeAmazonDynamoDbOperationsApi)
]
