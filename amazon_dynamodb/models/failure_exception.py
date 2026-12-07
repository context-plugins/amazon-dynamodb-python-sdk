from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class FailureException(SdkBaseModel):
    exception_name: Optional[str] = Field(default=UNSET, alias="ExceptionName")
    """Exception name."""

    exception_description: Optional[str] = Field(default=UNSET, alias="ExceptionDescription")
    """Description of the failure."""


class FailureExceptionDict(TypedDict):
    exception_name: NotRequired[str]
    exception_description: NotRequired[str]
