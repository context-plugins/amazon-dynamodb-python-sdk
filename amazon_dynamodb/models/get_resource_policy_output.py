from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetResourcePolicyOutput(SdkBaseModel):
    policy: Optional[str] = Field(default=UNSET, alias="Policy")
    """The resource-based policy document attached to the resource, which can be a table or stream, in JSON format."""

    revision_id: Optional[str] = Field(default=UNSET, alias="RevisionId")
    """A unique string that represents the revision ID of the policy. If you're comparing revision IDs, make sure to
    always use string comparison logic."""


class GetResourcePolicyOutputDict(TypedDict):
    policy: NotRequired[str]
    revision_id: NotRequired[str]
