from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ExportTableToPointInTimeErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ExportTableToPointInTimeError:
    def map(self, status_code: int, content: bytes) -> ExportTableToPointInTimeErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


export_table_to_point_in_time_error_mapper: Final[
    ErrorMapper[ExportTableToPointInTimeErrorBody]
] = _ExportTableToPointInTimeError()
