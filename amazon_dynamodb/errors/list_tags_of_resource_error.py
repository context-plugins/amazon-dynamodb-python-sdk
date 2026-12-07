from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListTagsOfResourceErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListTagsOfResourceError:
    def map(self, status_code: int, content: bytes) -> ListTagsOfResourceErrorBody:
        match status_code:
            case 400 | 421 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_tags_of_resource_error_mapper: Final[ErrorMapper[ListTagsOfResourceErrorBody]] = _ListTagsOfResourceError()
