from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetRecordsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetRecordsError:
    def map(self, status_code: int, content: bytes) -> GetRecordsErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_records_error_mapper: Final[ErrorMapper[GetRecordsErrorBody]] = _GetRecordsError()
