from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ExportType(str, Enum):
    """The type of export that was performed. Valid values are FULL_EXPORT or INCREMENTAL_EXPORT."""

    FULL_EXPORT = "FULL_EXPORT"
    INCREMENTAL_EXPORT = "INCREMENTAL_EXPORT"

    __str__ = str.__str__


ExportTypeOrStr: TypeAlias = Annotated[ExportType | str, open_enum_validator(ExportType)]
