from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ExportTypeExportTableToPointInTimeInput(str, Enum):
    """Choice of whether to execute as a full export or incremental export. Valid values are FULL_EXPORT or
    INCREMENTAL_EXPORT. The default value is FULL_EXPORT. If INCREMENTAL_EXPORT is provided, the
    IncrementalExportSpecification must also be used."""

    FULL_EXPORT = "FULL_EXPORT"
    INCREMENTAL_EXPORT = "INCREMENTAL_EXPORT"

    __str__ = str.__str__


ExportTypeExportTableToPointInTimeInputOrStr: TypeAlias = Annotated[
    ExportTypeExportTableToPointInTimeInput | str, open_enum_validator(ExportTypeExportTableToPointInTimeInput)
]
