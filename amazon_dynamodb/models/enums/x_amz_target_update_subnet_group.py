from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateSubnetGroup(str, Enum):
    AMAZON_DAXV3_UPDATE_SUBNET_GROUP = "AmazonDAXV3.UpdateSubnetGroup"

    __str__ = str.__str__


XAmzTargetUpdateSubnetGroupOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateSubnetGroup | str, open_enum_validator(XAmzTargetUpdateSubnetGroup)
]
