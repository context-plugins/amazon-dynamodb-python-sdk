from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeTableErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeTableError:
    def map(self, status_code: int, content: bytes) -> DescribeTableErrorBody:
        match status_code:
            case 400 | 421 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_table_error_mapper: Final[ErrorMapper[DescribeTableErrorBody]] = _DescribeTableError()
