from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .tag_model import TagModel, TagModelDict


class TagResourceInput(SdkBaseModel):
    resource_arn: str = Field(alias="ResourceArn")
    """Identifies the Amazon DynamoDB resource to which tags should be added. This value is an Amazon Resource Name
    (ARN)."""

    tags: list[TagModel] = Field(alias="Tags")
    """The tags to be assigned to the Amazon DynamoDB resource."""


class TagResourceInputDict(TypedDict):
    resource_arn: str
    tags: list[TagModelDict]
