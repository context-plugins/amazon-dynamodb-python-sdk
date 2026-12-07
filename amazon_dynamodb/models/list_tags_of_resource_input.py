from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListTagsOfResourceInput(SdkBaseModel):
    resource_arn: str = Field(alias="ResourceArn")
    """The Amazon DynamoDB resource with tags to be listed. This value is an Amazon Resource Name (ARN)."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """An optional string that, if supplied, must be copied from the output of a previous call to ListTagOfResource.
    When provided in this manner, this API fetches the next page of results."""


class ListTagsOfResourceInputDict(TypedDict):
    resource_arn: str
    next_token: NotRequired[str]
