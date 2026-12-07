from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TableClassTableClassSummary(str, Enum):
    """The table class of the specified table. Valid values are STANDARD and STANDARD_INFREQUENT_ACCESS."""

    STANDARD = "STANDARD"
    STANDARD_INFREQUENT_ACCESS = "STANDARD_INFREQUENT_ACCESS"

    __str__ = str.__str__


TableClassTableClassSummaryOrStr: TypeAlias = Annotated[
    TableClassTableClassSummary | str, open_enum_validator(TableClassTableClassSummary)
]
