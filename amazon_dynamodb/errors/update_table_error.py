from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdateTableErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdateTableError:
    def map(self, status_code: int, content: bytes) -> UpdateTableErrorBody:
        match status_code:
            case 400 | 421 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_table_error_mapper: Final[ErrorMapper[UpdateTableErrorBody]] = _UpdateTableError()
