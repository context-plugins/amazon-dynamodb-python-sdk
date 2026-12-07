from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

Query2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _Query2Error:
    def map(self, status_code: int, content: bytes) -> Query2ErrorBody:
        match status_code:
            case 400 | 421 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


query2_error_mapper: Final[ErrorMapper[Query2ErrorBody]] = _Query2Error()
