from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

TransactWriteItemsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _TransactWriteItemsError:
    def map(self, status_code: int, content: bytes) -> TransactWriteItemsErrorBody:
        match status_code:
            case 400 | 421 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


transact_write_items_error_mapper: Final[ErrorMapper[TransactWriteItemsErrorBody]] = _TransactWriteItemsError()
