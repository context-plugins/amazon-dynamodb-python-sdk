from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteTableErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteTableError:
    def map(self, status_code: int, content: bytes) -> DeleteTableErrorBody:
        match status_code:
            case 400 | 421 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_table_error_mapper: Final[ErrorMapper[DeleteTableErrorBody]] = _DeleteTableError()
