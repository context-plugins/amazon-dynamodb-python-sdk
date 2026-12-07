from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DaxSseSpecification(SdkBaseModel):
    enabled: bool = Field(alias="Enabled")
    """Indicates whether server-side encryption is enabled (true) or disabled (false) on the cluster."""


class DaxSseSpecificationDict(TypedDict):
    enabled: bool
