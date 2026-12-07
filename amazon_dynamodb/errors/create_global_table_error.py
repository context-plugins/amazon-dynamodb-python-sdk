from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateGlobalTableErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateGlobalTableError:
    def map(self, status_code: int, content: bytes) -> CreateGlobalTableErrorBody:
        match status_code:
            case 400 | 421 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_global_table_error_mapper: Final[ErrorMapper[CreateGlobalTableErrorBody]] = _CreateGlobalTableError()
