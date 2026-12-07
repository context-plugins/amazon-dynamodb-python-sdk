from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdateContinuousBackupsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdateContinuousBackupsError:
    def map(self, status_code: int, content: bytes) -> UpdateContinuousBackupsErrorBody:
        match status_code:
            case 400 | 421 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_continuous_backups_error_mapper: Final[
    ErrorMapper[UpdateContinuousBackupsErrorBody]
] = _UpdateContinuousBackupsError()
