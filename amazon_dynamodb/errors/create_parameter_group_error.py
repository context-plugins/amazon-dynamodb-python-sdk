from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateParameterGroupErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateParameterGroupError:
    def map(self, status_code: int, content: bytes) -> CreateParameterGroupErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_parameter_group_error_mapper: Final[ErrorMapper[CreateParameterGroupErrorBody]] = _CreateParameterGroupError()
