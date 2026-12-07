from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .throttling_reason import ThrottlingReason, ThrottlingReasonDict


class ProvisionedThroughputExceededExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET
    """You exceeded your maximum allowed provisioned throughput."""

    throttling_reasons: Optional[list[ThrottlingReason]] = Field(default=UNSET, alias="ThrottlingReasons")
    """A list of ThrottlingReason that provide detailed diagnostic information about why the request was throttled."""


class ProvisionedThroughputExceededExceptionErrorDict(TypedDict):
    message: NotRequired[str]
    throttling_reasons: NotRequired[list[ThrottlingReasonDict]]
