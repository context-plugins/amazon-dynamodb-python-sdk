from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListExportsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListExportsError:
    def map(self, status_code: int, content: bytes) -> ListExportsErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_exports_error_mapper: Final[ErrorMapper[ListExportsErrorBody]] = _ListExportsError()
