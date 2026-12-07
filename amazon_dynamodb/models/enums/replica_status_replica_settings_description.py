from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ReplicaStatusReplicaSettingsDescription(str, Enum):
    """The current state of the Region: CREATING - The Region is being created. UPDATING - The Region is being updated.
    DELETING - The Region is being deleted. ACTIVE - The Region is ready for use."""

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


ReplicaStatusReplicaSettingsDescriptionOrStr: TypeAlias = Annotated[
    ReplicaStatusReplicaSettingsDescription | str, open_enum_validator(ReplicaStatusReplicaSettingsDescription)
]
