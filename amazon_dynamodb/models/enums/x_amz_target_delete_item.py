from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteItem(str, Enum):
    DYNAMO_DB_20120810_DELETE_ITEM = "DynamoDB_20120810.DeleteItem"

    __str__ = str.__str__


XAmzTargetDeleteItemOrStr: TypeAlias = Annotated[XAmzTargetDeleteItem | str, open_enum_validator(XAmzTargetDeleteItem)]
