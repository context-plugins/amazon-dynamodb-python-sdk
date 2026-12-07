from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

IncreaseReplicationFactorErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _IncreaseReplicationFactorError:
    def map(self, status_code: int, content: bytes) -> IncreaseReplicationFactorErrorBody:
        match status_code:
            case 400 | 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


increase_replication_factor_error_mapper: Final[
    ErrorMapper[IncreaseReplicationFactorErrorBody]
] = _IncreaseReplicationFactorError()
