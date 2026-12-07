from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeTableReplicaAutoScaling(str, Enum):
    DYNAMO_DB_20120810_DESCRIBE_TABLE_REPLICA_AUTO_SCALING = "DynamoDB_20120810.DescribeTableReplicaAutoScaling"

    __str__ = str.__str__


XAmzTargetDescribeTableReplicaAutoScalingOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeTableReplicaAutoScaling | str, open_enum_validator(XAmzTargetDescribeTableReplicaAutoScaling)
]
