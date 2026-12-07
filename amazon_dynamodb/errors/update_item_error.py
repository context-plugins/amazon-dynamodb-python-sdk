from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdateItemErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdateItemError:
    def map(self, status_code: int, content: bytes) -> UpdateItemErrorBody:
        match status_code:
            case 400 | 421 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_item_error_mapper: Final[ErrorMapper[UpdateItemErrorBody]] = _UpdateItemError()
