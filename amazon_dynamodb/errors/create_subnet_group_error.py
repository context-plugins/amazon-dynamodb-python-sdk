from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateSubnetGroupErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateSubnetGroupError:
    def map(self, status_code: int, content: bytes) -> CreateSubnetGroupErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_subnet_group_error_mapper: Final[ErrorMapper[CreateSubnetGroupErrorBody]] = _CreateSubnetGroupError()
