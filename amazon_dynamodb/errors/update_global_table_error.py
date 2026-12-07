from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdateGlobalTableErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdateGlobalTableError:
    def map(self, status_code: int, content: bytes) -> UpdateGlobalTableErrorBody:
        match status_code:
            case 400 | 421 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_global_table_error_mapper: Final[ErrorMapper[UpdateGlobalTableErrorBody]] = _UpdateGlobalTableError()
