from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteParameterGroupErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteParameterGroupError:
    def map(self, status_code: int, content: bytes) -> DeleteParameterGroupErrorBody:
        match status_code:
            case 400 | 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_parameter_group_error_mapper: Final[ErrorMapper[DeleteParameterGroupErrorBody]] = _DeleteParameterGroupError()
