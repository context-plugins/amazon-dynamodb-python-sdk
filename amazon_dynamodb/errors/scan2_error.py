from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

Scan2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _Scan2Error:
    def map(self, status_code: int, content: bytes) -> Scan2ErrorBody:
        match status_code:
            case 400 | 421 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


scan2_error_mapper: Final[ErrorMapper[Scan2ErrorBody]] = _Scan2Error()
