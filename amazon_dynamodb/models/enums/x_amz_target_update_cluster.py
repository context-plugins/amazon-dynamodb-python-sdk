from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateCluster(str, Enum):
    AMAZON_DAXV3_UPDATE_CLUSTER = "AmazonDAXV3.UpdateCluster"

    __str__ = str.__str__


XAmzTargetUpdateClusterOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateCluster | str, open_enum_validator(XAmzTargetUpdateCluster)
]
