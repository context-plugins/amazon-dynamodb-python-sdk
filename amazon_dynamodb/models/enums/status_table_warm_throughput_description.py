from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusTableWarmThroughputDescription(str, Enum):
    """Represents warm throughput value of the base table."""

    CREATING = "CREATING"
    UPDATING = "UPDATING"
    DELETING = "DELETING"
    ACTIVE = "ACTIVE"
    INACCESSIBLE_ENCRYPTION_CREDENTIALS = "INACCESSIBLE_ENCRYPTION_CREDENTIALS"
    ARCHIVING = "ARCHIVING"
    ARCHIVED = "ARCHIVED"
    REPLICATION_NOT_AUTHORIZED = "REPLICATION_NOT_AUTHORIZED"

    __str__ = str.__str__


StatusTableWarmThroughputDescriptionOrStr: TypeAlias = Annotated[
    StatusTableWarmThroughputDescription | str, open_enum_validator(StatusTableWarmThroughputDescription)
]
