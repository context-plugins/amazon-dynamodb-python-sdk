from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdateContributorInsightsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdateContributorInsightsError:
    def map(self, status_code: int, content: bytes) -> UpdateContributorInsightsErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_contributor_insights_error_mapper: Final[
    ErrorMapper[UpdateContributorInsightsErrorBody]
] = _UpdateContributorInsightsError()
