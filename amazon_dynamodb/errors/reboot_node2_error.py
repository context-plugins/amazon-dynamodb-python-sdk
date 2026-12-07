from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

RebootNode2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _RebootNode2Error:
    def map(self, status_code: int, content: bytes) -> RebootNode2ErrorBody:
        match status_code:
            case 400 | 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


reboot_node2_error_mapper: Final[ErrorMapper[RebootNode2ErrorBody]] = _RebootNode2Error()
