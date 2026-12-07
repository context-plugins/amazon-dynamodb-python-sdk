from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeleteParameterGroupResponse(SdkBaseModel):
    deletion_message: Optional[str] = Field(default=UNSET, alias="DeletionMessage")
    """A user-specified message for this action (i.e., a reason for deleting the parameter group)."""


class DeleteParameterGroupResponseDict(TypedDict):
    deletion_message: NotRequired[str]
