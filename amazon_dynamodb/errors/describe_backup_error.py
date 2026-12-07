from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeBackupErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeBackupError:
    def map(self, status_code: int, content: bytes) -> DescribeBackupErrorBody:
        match status_code:
            case 400 | 421 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_backup_error_mapper: Final[ErrorMapper[DescribeBackupErrorBody]] = _DescribeBackupError()
