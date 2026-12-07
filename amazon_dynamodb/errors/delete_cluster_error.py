from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteClusterErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteClusterError:
    def map(self, status_code: int, content: bytes) -> DeleteClusterErrorBody:
        match status_code:
            case 400 | 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_cluster_error_mapper: Final[ErrorMapper[DeleteClusterErrorBody]] = _DeleteClusterError()
