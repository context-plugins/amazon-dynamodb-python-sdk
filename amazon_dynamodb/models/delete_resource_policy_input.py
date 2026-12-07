from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeleteResourcePolicyInput(SdkBaseModel):
    resource_arn: str = Field(alias="ResourceArn")
    """The Amazon Resource Name (ARN) of the DynamoDB resource from which the policy will be removed. The resources you
    can specify include tables and streams. If you remove the policy of a table, it will also remove the permissions for
    the table's indexes defined in that policy document. This is because index permissions are defined in the table's
    policy."""

    expected_revision_id: Optional[str] = Field(default=UNSET, alias="ExpectedRevisionId")
    """A string value that you can use to conditionally delete your policy. When you provide an expected revision ID, if
    the revision ID of the existing policy on the resource doesn't match or if there's no policy attached to the
    resource, the request will fail and return a PolicyNotFoundException."""


class DeleteResourcePolicyInputDict(TypedDict):
    resource_arn: str
    expected_revision_id: NotRequired[str]
