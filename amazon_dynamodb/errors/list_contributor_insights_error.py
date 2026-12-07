from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListContributorInsightsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListContributorInsightsError:
    def map(self, status_code: int, content: bytes) -> ListContributorInsightsErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_contributor_insights_error_mapper: Final[
    ErrorMapper[ListContributorInsightsErrorBody]
] = _ListContributorInsightsError()
