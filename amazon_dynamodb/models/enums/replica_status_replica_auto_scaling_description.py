from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ReplicaStatusReplicaAutoScalingDescription(str, Enum):
    """The current state of the replica: CREATING - The replica is being created. UPDATING - The replica is being
    updated. DELETING - The replica is being deleted. ACTIVE - The replica is ready for use."""

    CREATING = "CREATING"
    CREATION_FAILED = "CREATION_FAILED"
    UPDATING = "UPDATING"
    DELETING = "DELETING"
    ACTIVE = "ACTIVE"
    REGION_DISABLED = "REGION_DISABLED"
    INACCESSIBLE_ENCRYPTION_CREDENTIALS = "INACCESSIBLE_ENCRYPTION_CREDENTIALS"
    ARCHIVING = "ARCHIVING"
    ARCHIVED = "ARCHIVED"
    REPLICATION_NOT_AUTHORIZED = "REPLICATION_NOT_AUTHORIZED"

    __str__ = str.__str__


ReplicaStatusReplicaAutoScalingDescriptionOrStr: TypeAlias = Annotated[
    ReplicaStatusReplicaAutoScalingDescription | str, open_enum_validator(ReplicaStatusReplicaAutoScalingDescription)
]
