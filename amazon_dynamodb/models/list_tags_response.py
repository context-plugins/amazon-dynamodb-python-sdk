from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .dax_tag import DaxTag, DaxTagDict


class ListTagsResponse(SdkBaseModel):
    tags: Optional[list[DaxTag]] = Field(default=UNSET, alias="Tags")
    """A list of tags currently associated with the DAX cluster."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If this value is present, there are additional results to be displayed. To retrieve them, call ListTags again,
    with NextToken set to this value."""


class ListTagsResponseDict(TypedDict):
    tags: NotRequired[list[DaxTagDict]]
    next_token: NotRequired[str]
