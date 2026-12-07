from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListGlobalTablesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListGlobalTablesError:
    def map(self, status_code: int, content: bytes) -> ListGlobalTablesErrorBody:
        match status_code:
            case 421 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_global_tables_error_mapper: Final[ErrorMapper[ListGlobalTablesErrorBody]] = _ListGlobalTablesError()
