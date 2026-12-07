from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDecreaseReplicationFactor(str, Enum):
    AMAZON_DAXV3_DECREASE_REPLICATION_FACTOR = "AmazonDAXV3.DecreaseReplicationFactor"

    __str__ = str.__str__


XAmzTargetDecreaseReplicationFactorOrStr: TypeAlias = Annotated[
    XAmzTargetDecreaseReplicationFactor | str, open_enum_validator(XAmzTargetDecreaseReplicationFactor)
]
