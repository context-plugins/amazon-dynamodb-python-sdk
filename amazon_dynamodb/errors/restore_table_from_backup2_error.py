from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

RestoreTableFromBackup2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _RestoreTableFromBackup2Error:
    def map(self, status_code: int, content: bytes) -> RestoreTableFromBackup2ErrorBody:
        match status_code:
            case 400 | 421 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


restore_table_from_backup2_error_mapper: Final[
    ErrorMapper[RestoreTableFromBackup2ErrorBody]
] = _RestoreTableFromBackup2Error()
