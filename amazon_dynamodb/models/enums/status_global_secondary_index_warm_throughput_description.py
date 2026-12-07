from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusGlobalSecondaryIndexWarmThroughputDescription(str, Enum):
    """Represents the warm throughput status being created or updated on a global secondary index. The status can only
    be UPDATING or ACTIVE."""

    CREATING = "CREATING"
    UPDATING = "UPDATING"
    DELETING = "DELETING"
    ACTIVE = "ACTIVE"

    __str__ = str.__str__


StatusGlobalSecondaryIndexWarmThroughputDescriptionOrStr: TypeAlias = Annotated[
    StatusGlobalSecondaryIndexWarmThroughputDescription | str,
    open_enum_validator(StatusGlobalSecondaryIndexWarmThroughputDescription),
]
