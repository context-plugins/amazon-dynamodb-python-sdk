from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListBulkOperationsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListBulkOperationsError:
    def map(self, status_code: int, content: bytes) -> ListBulkOperationsErrorBody:
        match status_code:
            case 421:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_bulk_operations_error_mapper: Final[ErrorMapper[ListBulkOperationsErrorBody]] = _ListBulkOperationsError()
