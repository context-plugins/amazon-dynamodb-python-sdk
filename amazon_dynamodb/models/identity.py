from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Identity(SdkBaseModel):
    principal_id: Optional[str] = Field(default=UNSET, alias="PrincipalId")
    """A unique identifier for the entity that made the call. For Time To Live, the principalId is
    "dynamodb.amazonaws.com"."""

    type_: Optional[str] = Field(default=UNSET, alias="Type")
    """The type of the identity. For Time To Live, the type is "Service"."""


class IdentityDict(TypedDict):
    principal_id: NotRequired[str]
    type_: NotRequired[str]
