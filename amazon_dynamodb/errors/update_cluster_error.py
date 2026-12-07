from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdateClusterErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdateClusterError:
    def map(self, status_code: int, content: bytes) -> UpdateClusterErrorBody:
        match status_code:
            case 400 | 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_cluster_error_mapper: Final[ErrorMapper[UpdateClusterErrorBody]] = _UpdateClusterError()
