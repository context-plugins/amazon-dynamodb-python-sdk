from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeBulkOperationErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeBulkOperationError:
    def map(self, status_code: int, content: bytes) -> DescribeBulkOperationErrorBody:
        match status_code:
            case 400 | 421:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_bulk_operation_error_mapper: Final[ErrorMapper[DescribeBulkOperationErrorBody]] = _DescribeBulkOperationError()
