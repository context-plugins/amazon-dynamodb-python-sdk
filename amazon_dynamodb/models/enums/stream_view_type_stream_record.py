from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StreamViewTypeStreamRecord(str, Enum):
    """The type of data from the modified DynamoDB item that was captured in this stream record: KEYS_ONLY - only the
    key attributes of the modified item. NEW_IMAGE - the entire item, as it appeared after it was modified. OLD_IMAGE -
    the entire item, as it appeared before it was modified. NEW_AND_OLD_IMAGES - both the new and the old item images of
    the item."""

    NEW_IMAGE = "NEW_IMAGE"
    OLD_IMAGE = "OLD_IMAGE"
    NEW_AND_OLD_IMAGES = "NEW_AND_OLD_IMAGES"
    KEYS_ONLY = "KEYS_ONLY"

    __str__ = str.__str__


StreamViewTypeStreamRecordOrStr: TypeAlias = Annotated[
    StreamViewTypeStreamRecord | str, open_enum_validator(StreamViewTypeStreamRecord)
]
