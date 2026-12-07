from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class UntagResourceInput(SdkBaseModel):
    resource_arn: str = Field(alias="ResourceArn")
    """The DynamoDB resource that the tags will be removed from. This value is an Amazon Resource Name (ARN)."""

    tag_keys: list[str] = Field(alias="TagKeys")
    """A list of tag keys. Existing tags of the resource whose keys are members of this list will be removed from the
    DynamoDB resource."""


class UntagResourceInputDict(TypedDict):
    resource_arn: str
    tag_keys: list[str]
