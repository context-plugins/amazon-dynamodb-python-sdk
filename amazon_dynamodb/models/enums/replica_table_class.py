from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ReplicaTableClass(str, Enum):
    """Replica-specific table class. If not specified, uses the source table's table class."""

    STANDARD = "STANDARD"
    STANDARD_INFREQUENT_ACCESS = "STANDARD_INFREQUENT_ACCESS"

    __str__ = str.__str__


ReplicaTableClassOrStr: TypeAlias = Annotated[ReplicaTableClass | str, open_enum_validator(ReplicaTableClass)]
