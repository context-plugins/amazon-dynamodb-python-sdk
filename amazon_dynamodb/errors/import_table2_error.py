from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ImportTable2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ImportTable2Error:
    def map(self, status_code: int, content: bytes) -> ImportTable2ErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


import_table2_error_mapper: Final[ErrorMapper[ImportTable2ErrorBody]] = _ImportTable2Error()
