from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdateTableReplicaAutoScalingErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdateTableReplicaAutoScalingError:
    def map(self, status_code: int, content: bytes) -> UpdateTableReplicaAutoScalingErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_table_replica_auto_scaling_error_mapper: Final[
    ErrorMapper[UpdateTableReplicaAutoScalingErrorBody]
] = _UpdateTableReplicaAutoScalingError()
