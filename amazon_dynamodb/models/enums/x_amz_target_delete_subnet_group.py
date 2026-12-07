from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteSubnetGroup(str, Enum):
    AMAZON_DAXV3_DELETE_SUBNET_GROUP = "AmazonDAXV3.DeleteSubnetGroup"

    __str__ = str.__str__


XAmzTargetDeleteSubnetGroupOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteSubnetGroup | str, open_enum_validator(XAmzTargetDeleteSubnetGroup)
]
