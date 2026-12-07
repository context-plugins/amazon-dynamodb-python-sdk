from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateBackupErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateBackupError:
    def map(self, status_code: int, content: bytes) -> CreateBackupErrorBody:
        match status_code:
            case 400 | 421 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_backup_error_mapper: Final[ErrorMapper[CreateBackupErrorBody]] = _CreateBackupError()
