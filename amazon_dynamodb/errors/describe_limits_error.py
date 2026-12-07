from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeLimitsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeLimitsError:
    def map(self, status_code: int, content: bytes) -> DescribeLimitsErrorBody:
        match status_code:
            case 421 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_limits_error_mapper: Final[ErrorMapper[DescribeLimitsErrorBody]] = _DescribeLimitsError()
