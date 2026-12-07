from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeGlobalTableSettingsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeGlobalTableSettingsError:
    def map(self, status_code: int, content: bytes) -> DescribeGlobalTableSettingsErrorBody:
        match status_code:
            case 400 | 421 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_global_table_settings_error_mapper: Final[
    ErrorMapper[DescribeGlobalTableSettingsErrorBody]
] = _DescribeGlobalTableSettingsError()
