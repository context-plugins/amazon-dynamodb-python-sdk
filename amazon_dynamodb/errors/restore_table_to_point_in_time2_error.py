from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

RestoreTableToPointInTime2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _RestoreTableToPointInTime2Error:
    def map(self, status_code: int, content: bytes) -> RestoreTableToPointInTime2ErrorBody:
        match status_code:
            case 400 | 421 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


restore_table_to_point_in_time2_error_mapper: Final[
    ErrorMapper[RestoreTableToPointInTime2ErrorBody]
] = _RestoreTableToPointInTime2Error()
