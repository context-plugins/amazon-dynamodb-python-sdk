from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetIncreaseReplicationFactor(str, Enum):
    AMAZON_DAXV3_INCREASE_REPLICATION_FACTOR = "AmazonDAXV3.IncreaseReplicationFactor"

    __str__ = str.__str__


XAmzTargetIncreaseReplicationFactorOrStr: TypeAlias = Annotated[
    XAmzTargetIncreaseReplicationFactor | str, open_enum_validator(XAmzTargetIncreaseReplicationFactor)
]
