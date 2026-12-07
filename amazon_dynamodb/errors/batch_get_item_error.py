from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

BatchGetItemErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _BatchGetItemError:
    def map(self, status_code: int, content: bytes) -> BatchGetItemErrorBody:
        match status_code:
            case 400 | 421 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


batch_get_item_error_mapper: Final[ErrorMapper[BatchGetItemErrorBody]] = _BatchGetItemError()
