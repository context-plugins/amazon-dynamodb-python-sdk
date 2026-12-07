from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class IndexStatusReplicaGlobalSecondaryIndexAutoScalingDescription(str, Enum):
    """The current state of the replica global secondary index: CREATING - The index is being created. UPDATING - The
    table/index configuration is being updated. The table/index remains available for data operations when UPDATING
    DELETING - The index is being deleted. ACTIVE - The index is ready for use."""

    CREATING = "CREATING"
    UPDATING = "UPDATING"
    DELETING = "DELETING"
    ACTIVE = "ACTIVE"

    __str__ = str.__str__


IndexStatusReplicaGlobalSecondaryIndexAutoScalingDescriptionOrStr: TypeAlias = Annotated[
    IndexStatusReplicaGlobalSecondaryIndexAutoScalingDescription | str,
    open_enum_validator(IndexStatusReplicaGlobalSecondaryIndexAutoScalingDescription),
]
