from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteItemErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteItemError:
    def map(self, status_code: int, content: bytes) -> DeleteItemErrorBody:
        match status_code:
            case 400 | 421 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_item_error_mapper: Final[ErrorMapper[DeleteItemErrorBody]] = _DeleteItemError()
