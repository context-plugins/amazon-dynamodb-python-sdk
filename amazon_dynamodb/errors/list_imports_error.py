from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListImportsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListImportsError:
    def map(self, status_code: int, content: bytes) -> ListImportsErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_imports_error_mapper: Final[ErrorMapper[ListImportsErrorBody]] = _ListImportsError()
