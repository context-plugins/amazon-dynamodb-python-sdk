from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdateGlobalTableSettingsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdateGlobalTableSettingsError:
    def map(self, status_code: int, content: bytes) -> UpdateGlobalTableSettingsErrorBody:
        match status_code:
            case 400 | 421 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_global_table_settings_error_mapper: Final[
    ErrorMapper[UpdateGlobalTableSettingsErrorBody]
] = _UpdateGlobalTableSettingsError()
