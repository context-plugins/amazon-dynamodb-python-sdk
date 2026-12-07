from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .delete_request import DeleteRequest, DeleteRequestDict
from .put_request import PutRequest, PutRequestDict


class WriteRequest(SdkBaseModel):
    put_request: Optional[PutRequest] = Field(default=UNSET, alias="PutRequest")
    delete_request: Optional[DeleteRequest] = Field(default=UNSET, alias="DeleteRequest")


class WriteRequestDict(TypedDict):
    put_request: NotRequired[PutRequestDict]
    delete_request: NotRequired[DeleteRequestDict]
