from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeDefaultParametersErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeDefaultParametersError:
    def map(self, status_code: int, content: bytes) -> DescribeDefaultParametersErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_default_parameters_error_mapper: Final[
    ErrorMapper[DescribeDefaultParametersErrorBody]
] = _DescribeDefaultParametersError()
