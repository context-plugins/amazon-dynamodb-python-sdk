from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ExecuteTransaction2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ExecuteTransaction2Error:
    def map(self, status_code: int, content: bytes) -> ExecuteTransaction2ErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


execute_transaction2_error_mapper: Final[ErrorMapper[ExecuteTransaction2ErrorBody]] = _ExecuteTransaction2Error()
