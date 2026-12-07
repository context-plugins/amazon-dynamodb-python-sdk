from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateItem(str, Enum):
    DYNAMO_DB_20120810_UPDATE_ITEM = "DynamoDB_20120810.UpdateItem"

    __str__ = str.__str__


XAmzTargetUpdateItemOrStr: TypeAlias = Annotated[XAmzTargetUpdateItem | str, open_enum_validator(XAmzTargetUpdateItem)]
