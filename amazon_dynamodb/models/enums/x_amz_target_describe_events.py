from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeEvents(str, Enum):
    AMAZON_DAXV3_DESCRIBE_EVENTS = "AmazonDAXV3.DescribeEvents"

    __str__ = str.__str__


XAmzTargetDescribeEventsOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeEvents | str, open_enum_validator(XAmzTargetDescribeEvents)
]
