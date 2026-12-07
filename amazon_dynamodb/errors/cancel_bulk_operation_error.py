from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CancelBulkOperationErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CancelBulkOperationError:
    def map(self, status_code: int, content: bytes) -> CancelBulkOperationErrorBody:
        match status_code:
            case 400 | 421:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


cancel_bulk_operation_error_mapper: Final[ErrorMapper[CancelBulkOperationErrorBody]] = _CancelBulkOperationError()
