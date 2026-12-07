from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SourceTypeEvent(str, Enum):
    """Specifies the origin of this event - a cluster, a parameter group, a node ID, etc."""

    CLUSTER = "CLUSTER"
    PARAMETER_GROUP = "PARAMETER_GROUP"
    SUBNET_GROUP = "SUBNET_GROUP"

    __str__ = str.__str__


SourceTypeEventOrStr: TypeAlias = Annotated[SourceTypeEvent | str, open_enum_validator(SourceTypeEvent)]
