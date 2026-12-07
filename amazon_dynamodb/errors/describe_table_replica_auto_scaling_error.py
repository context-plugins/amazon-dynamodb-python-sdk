from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeTableReplicaAutoScalingErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeTableReplicaAutoScalingError:
    def map(self, status_code: int, content: bytes) -> DescribeTableReplicaAutoScalingErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_table_replica_auto_scaling_error_mapper: Final[
    ErrorMapper[DescribeTableReplicaAutoScalingErrorBody]
] = _DescribeTableReplicaAutoScalingError()
