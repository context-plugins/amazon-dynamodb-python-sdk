from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TableClassUpdateTableInput(str, Enum):
    """The table class of the table to be updated. Valid values are STANDARD and STANDARD_INFREQUENT_ACCESS."""

    STANDARD = "STANDARD"
    STANDARD_INFREQUENT_ACCESS = "STANDARD_INFREQUENT_ACCESS"

    __str__ = str.__str__


TableClassUpdateTableInputOrStr: TypeAlias = Annotated[
    TableClassUpdateTableInput | str, open_enum_validator(TableClassUpdateTableInput)
]
