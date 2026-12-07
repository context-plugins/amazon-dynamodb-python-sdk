from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

RestoreTableToPointInTimeErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _RestoreTableToPointInTimeError:
    def map(self, status_code: int, content: bytes) -> RestoreTableToPointInTimeErrorBody:
        match status_code:
            case 400 | 421 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


restore_table_to_point_in_time_error_mapper: Final[
    ErrorMapper[RestoreTableToPointInTimeErrorBody]
] = _RestoreTableToPointInTimeError()
