from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeParameterGroupsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeParameterGroupsError:
    def map(self, status_code: int, content: bytes) -> DescribeParameterGroupsErrorBody:
        match status_code:
            case 400 | 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_parameter_groups_error_mapper: Final[
    ErrorMapper[DescribeParameterGroupsErrorBody]
] = _DescribeParameterGroupsError()
