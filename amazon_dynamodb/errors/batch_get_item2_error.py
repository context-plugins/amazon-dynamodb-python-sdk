from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

BatchGetItem2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _BatchGetItem2Error:
    def map(self, status_code: int, content: bytes) -> BatchGetItem2ErrorBody:
        match status_code:
            case 400 | 421 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


batch_get_item2_error_mapper: Final[ErrorMapper[BatchGetItem2ErrorBody]] = _BatchGetItem2Error()
