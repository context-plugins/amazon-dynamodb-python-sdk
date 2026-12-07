from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetItem(str, Enum):
    DYNAMO_DB_20120810_GET_ITEM = "DynamoDB_20120810.GetItem"

    __str__ = str.__str__


XAmzTargetGetItemOrStr: TypeAlias = Annotated[XAmzTargetGetItem | str, open_enum_validator(XAmzTargetGetItem)]
