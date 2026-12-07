from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeLimits(str, Enum):
    DYNAMO_DB_20120810_DESCRIBE_LIMITS = "DynamoDB_20120810.DescribeLimits"

    __str__ = str.__str__


XAmzTargetDescribeLimitsOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeLimits | str, open_enum_validator(XAmzTargetDescribeLimits)
]
