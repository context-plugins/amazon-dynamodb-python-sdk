from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeSubnetGroups(str, Enum):
    AMAZON_DAXV3_DESCRIBE_SUBNET_GROUPS = "AmazonDAXV3.DescribeSubnetGroups"

    __str__ = str.__str__


XAmzTargetDescribeSubnetGroupsOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeSubnetGroups | str, open_enum_validator(XAmzTargetDescribeSubnetGroups)
]
