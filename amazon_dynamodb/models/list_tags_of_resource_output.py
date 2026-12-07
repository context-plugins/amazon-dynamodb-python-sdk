from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_model import TagModel, TagModelDict


class ListTagsOfResourceOutput(SdkBaseModel):
    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The tags currently associated with the Amazon DynamoDB resource."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If this value is returned, there are additional results to be displayed. To retrieve them, call
    ListTagsOfResource again, with NextToken set to this value."""


class ListTagsOfResourceOutputDict(TypedDict):
    tags: NotRequired[list[TagModelDict]]
    next_token: NotRequired[str]
