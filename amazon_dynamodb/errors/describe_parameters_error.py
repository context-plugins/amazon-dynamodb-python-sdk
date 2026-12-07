from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeParametersErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeParametersError:
    def map(self, status_code: int, content: bytes) -> DescribeParametersErrorBody:
        match status_code:
            case 400 | 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_parameters_error_mapper: Final[ErrorMapper[DescribeParametersErrorBody]] = _DescribeParametersError()
