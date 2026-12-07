from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ScanErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ScanError:
    def map(self, status_code: int, content: bytes) -> ScanErrorBody:
        match status_code:
            case 400 | 421 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


scan_error_mapper: Final[ErrorMapper[ScanErrorBody]] = _ScanError()
