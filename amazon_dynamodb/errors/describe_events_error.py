from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeEventsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeEventsError:
    def map(self, status_code: int, content: bytes) -> DescribeEventsErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_events_error_mapper: Final[ErrorMapper[DescribeEventsErrorBody]] = _DescribeEventsError()
