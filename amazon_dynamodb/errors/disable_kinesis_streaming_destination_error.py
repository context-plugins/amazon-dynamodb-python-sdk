from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DisableKinesisStreamingDestinationErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DisableKinesisStreamingDestinationError:
    def map(self, status_code: int, content: bytes) -> DisableKinesisStreamingDestinationErrorBody:
        match status_code:
            case 400 | 421 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


disable_kinesis_streaming_destination_error_mapper: Final[
    ErrorMapper[DisableKinesisStreamingDestinationErrorBody]
] = _DisableKinesisStreamingDestinationError()
