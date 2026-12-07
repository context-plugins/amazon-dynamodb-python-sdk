from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteCluster(str, Enum):
    AMAZON_DAXV3_DELETE_CLUSTER = "AmazonDAXV3.DeleteCluster"

    __str__ = str.__str__


XAmzTargetDeleteClusterOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteCluster | str, open_enum_validator(XAmzTargetDeleteCluster)
]
