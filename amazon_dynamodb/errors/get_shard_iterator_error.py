from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetShardIteratorErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetShardIteratorError:
    def map(self, status_code: int, content: bytes) -> GetShardIteratorErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_shard_iterator_error_mapper: Final[ErrorMapper[GetShardIteratorErrorBody]] = _GetShardIteratorError()
