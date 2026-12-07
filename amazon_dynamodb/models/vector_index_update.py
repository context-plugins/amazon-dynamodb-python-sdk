from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .create_vector_index_action import CreateVectorIndexAction, CreateVectorIndexActionDict
from .delete_vector_index_action import DeleteVectorIndexAction, DeleteVectorIndexActionDict


class VectorIndexUpdate(SdkBaseModel):
    create: Optional[CreateVectorIndexAction] = Field(default=UNSET, alias="Create")
    delete: Optional[DeleteVectorIndexAction] = Field(default=UNSET, alias="Delete")


class VectorIndexUpdateDict(TypedDict):
    create: NotRequired[CreateVectorIndexActionDict]
    delete: NotRequired[DeleteVectorIndexActionDict]
