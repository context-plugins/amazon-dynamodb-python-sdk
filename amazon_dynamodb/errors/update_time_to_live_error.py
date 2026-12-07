from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdateTimeToLiveErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdateTimeToLiveError:
    def map(self, status_code: int, content: bytes) -> UpdateTimeToLiveErrorBody:
        match status_code:
            case 400 | 421 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_time_to_live_error_mapper: Final[ErrorMapper[UpdateTimeToLiveErrorBody]] = _UpdateTimeToLiveError()
