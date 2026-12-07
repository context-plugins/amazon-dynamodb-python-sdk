from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeSubnetGroupsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeSubnetGroupsError:
    def map(self, status_code: int, content: bytes) -> DescribeSubnetGroupsErrorBody:
        match status_code:
            case 400 | 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_subnet_groups_error_mapper: Final[ErrorMapper[DescribeSubnetGroupsErrorBody]] = _DescribeSubnetGroupsError()
