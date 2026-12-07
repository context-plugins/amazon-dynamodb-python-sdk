from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeleteResourcePolicyOutput(SdkBaseModel):
    revision_id: Optional[str] = Field(default=UNSET, alias="RevisionId")
    """A unique string that represents the revision ID of the policy. If you're comparing revision IDs, make sure to
    always use string comparison logic. This value will be empty if you make a request against a resource without a
    policy."""


class DeleteResourcePolicyOutputDict(TypedDict):
    revision_id: NotRequired[str]
