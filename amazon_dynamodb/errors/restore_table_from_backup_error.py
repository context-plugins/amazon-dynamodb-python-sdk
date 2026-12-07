from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

RestoreTableFromBackupErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _RestoreTableFromBackupError:
    def map(self, status_code: int, content: bytes) -> RestoreTableFromBackupErrorBody:
        match status_code:
            case 400 | 421 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


restore_table_from_backup_error_mapper: Final[
    ErrorMapper[RestoreTableFromBackupErrorBody]
] = _RestoreTableFromBackupError()
