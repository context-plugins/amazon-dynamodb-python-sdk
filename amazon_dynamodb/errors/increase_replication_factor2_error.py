from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

IncreaseReplicationFactor2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _IncreaseReplicationFactor2Error:
    def map(self, status_code: int, content: bytes) -> IncreaseReplicationFactor2ErrorBody:
        match status_code:
            case 400 | 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


increase_replication_factor2_error_mapper: Final[
    ErrorMapper[IncreaseReplicationFactor2ErrorBody]
] = _IncreaseReplicationFactor2Error()
