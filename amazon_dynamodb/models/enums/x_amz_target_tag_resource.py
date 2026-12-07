from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetTagResource(str, Enum):
    DYNAMO_DB_20120810_TAG_RESOURCE = "DynamoDB_20120810.TagResource"

    __str__ = str.__str__


XAmzTargetTagResourceOrStr: TypeAlias = Annotated[
    XAmzTargetTagResource | str, open_enum_validator(XAmzTargetTagResource)
]
