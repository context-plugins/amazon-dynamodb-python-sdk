from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

TransactGetItems2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _TransactGetItems2Error:
    def map(self, status_code: int, content: bytes) -> TransactGetItems2ErrorBody:
        match status_code:
            case 400 | 421 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


transact_get_items2_error_mapper: Final[ErrorMapper[TransactGetItems2ErrorBody]] = _TransactGetItems2Error()
