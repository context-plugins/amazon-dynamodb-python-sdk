from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TableClassOverride(str, Enum):
    """Replica-specific table class. If not specified, uses the source table's table class."""

    STANDARD = "STANDARD"
    STANDARD_INFREQUENT_ACCESS = "STANDARD_INFREQUENT_ACCESS"

    __str__ = str.__str__


TableClassOverrideOrStr: TypeAlias = Annotated[TableClassOverride | str, open_enum_validator(TableClassOverride)]
