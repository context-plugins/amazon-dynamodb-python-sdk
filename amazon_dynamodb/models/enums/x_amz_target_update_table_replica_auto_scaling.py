from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateTableReplicaAutoScaling(str, Enum):
    DYNAMO_DB_20120810_UPDATE_TABLE_REPLICA_AUTO_SCALING = "DynamoDB_20120810.UpdateTableReplicaAutoScaling"

    __str__ = str.__str__


XAmzTargetUpdateTableReplicaAutoScalingOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateTableReplicaAutoScaling | str, open_enum_validator(XAmzTargetUpdateTableReplicaAutoScaling)
]
