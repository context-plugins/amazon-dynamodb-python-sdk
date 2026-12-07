from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeParameterGroups(str, Enum):
    AMAZON_DAXV3_DESCRIBE_PARAMETER_GROUPS = "AmazonDAXV3.DescribeParameterGroups"

    __str__ = str.__str__


XAmzTargetDescribeParameterGroupsOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeParameterGroups | str, open_enum_validator(XAmzTargetDescribeParameterGroups)
]
