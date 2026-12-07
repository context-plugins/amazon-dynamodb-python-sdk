from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateClusterErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateClusterError:
    def map(self, status_code: int, content: bytes) -> CreateClusterErrorBody:
        match status_code:
            case 400 | 402 | 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_cluster_error_mapper: Final[ErrorMapper[CreateClusterErrorBody]] = _CreateClusterError()
