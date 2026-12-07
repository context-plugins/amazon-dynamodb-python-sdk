from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

StartBulkPutItemsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _StartBulkPutItemsError:
    def map(self, status_code: int, content: bytes) -> StartBulkPutItemsErrorBody:
        match status_code:
            case 400 | 421:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


start_bulk_put_items_error_mapper: Final[ErrorMapper[StartBulkPutItemsErrorBody]] = _StartBulkPutItemsError()
