from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ReplicaStatus(str, Enum):
    """The current state of the replica: CREATING - The replica is being created. UPDATING - The replica is being
    updated. DELETING - The replica is being deleted. ACTIVE - The replica is ready for use. REGION_DISABLED - The
    replica is inaccessible because the Amazon Web Services Region has been disabled. If the Amazon Web Services Region
    remains inaccessible for more than 20 hours, DynamoDB will remove this replica from the replication group. The
    replica will not be deleted and replication will stop from and to this region. INACCESSIBLE_ENCRYPTION_CREDENTIALS -
    The KMS key used to encrypt the table"""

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


ReplicaStatusOrStr: TypeAlias = Annotated[ReplicaStatus | str, open_enum_validator(ReplicaStatus)]
