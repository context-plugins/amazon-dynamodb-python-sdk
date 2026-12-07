from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeStreamErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeStreamError:
    def map(self, status_code: int, content: bytes) -> DescribeStreamErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_stream_error_mapper: Final[ErrorMapper[DescribeStreamErrorBody]] = _DescribeStreamError()
