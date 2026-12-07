from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DecreaseReplicationFactorErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DecreaseReplicationFactorError:
    def map(self, status_code: int, content: bytes) -> DecreaseReplicationFactorErrorBody:
        match status_code:
            case 400 | 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


decrease_replication_factor_error_mapper: Final[
    ErrorMapper[DecreaseReplicationFactorErrorBody]
] = _DecreaseReplicationFactorError()
