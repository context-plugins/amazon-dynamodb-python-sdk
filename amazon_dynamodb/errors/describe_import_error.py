from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeImportErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeImportError:
    def map(self, status_code: int, content: bytes) -> DescribeImportErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_import_error_mapper: Final[ErrorMapper[DescribeImportErrorBody]] = _DescribeImportError()
