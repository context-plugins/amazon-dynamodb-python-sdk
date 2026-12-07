from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DecreaseReplicationFactor2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DecreaseReplicationFactor2Error:
    def map(self, status_code: int, content: bytes) -> DecreaseReplicationFactor2ErrorBody:
        match status_code:
            case 400 | 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


decrease_replication_factor2_error_mapper: Final[
    ErrorMapper[DecreaseReplicationFactor2ErrorBody]
] = _DecreaseReplicationFactor2Error()
