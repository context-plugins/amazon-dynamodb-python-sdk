from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

TransactGetItemsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _TransactGetItemsError:
    def map(self, status_code: int, content: bytes) -> TransactGetItemsErrorBody:
        match status_code:
            case 400 | 421 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


transact_get_items_error_mapper: Final[ErrorMapper[TransactGetItemsErrorBody]] = _TransactGetItemsError()
