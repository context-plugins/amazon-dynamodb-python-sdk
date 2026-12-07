from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ExecuteTransactionErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ExecuteTransactionError:
    def map(self, status_code: int, content: bytes) -> ExecuteTransactionErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


execute_transaction_error_mapper: Final[ErrorMapper[ExecuteTransactionErrorBody]] = _ExecuteTransactionError()
