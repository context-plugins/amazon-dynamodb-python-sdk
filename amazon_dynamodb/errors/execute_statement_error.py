from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ExecuteStatementErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ExecuteStatementError:
    def map(self, status_code: int, content: bytes) -> ExecuteStatementErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


execute_statement_error_mapper: Final[ErrorMapper[ExecuteStatementErrorBody]] = _ExecuteStatementError()
