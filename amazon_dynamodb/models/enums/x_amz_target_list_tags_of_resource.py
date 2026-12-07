from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListTagsOfResource(str, Enum):
    DYNAMO_DB_20120810_LIST_TAGS_OF_RESOURCE = "DynamoDB_20120810.ListTagsOfResource"

    __str__ = str.__str__


XAmzTargetListTagsOfResourceOrStr: TypeAlias = Annotated[
    XAmzTargetListTagsOfResource | str, open_enum_validator(XAmzTargetListTagsOfResource)
]
