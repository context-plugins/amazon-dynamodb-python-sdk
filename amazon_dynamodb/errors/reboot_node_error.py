from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

RebootNodeErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _RebootNodeError:
    def map(self, status_code: int, content: bytes) -> RebootNodeErrorBody:
        match status_code:
            case 400 | 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


reboot_node_error_mapper: Final[ErrorMapper[RebootNodeErrorBody]] = _RebootNodeError()
