from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .create_global_secondary_index_action import CreateGlobalSecondaryIndexAction, CreateGlobalSecondaryIndexActionDict
from .delete_global_secondary_index_action import DeleteGlobalSecondaryIndexAction, DeleteGlobalSecondaryIndexActionDict
from .update_global_secondary_index_action import UpdateGlobalSecondaryIndexAction, UpdateGlobalSecondaryIndexActionDict


class GlobalSecondaryIndexUpdate(SdkBaseModel):
    update: Optional[UpdateGlobalSecondaryIndexAction] = Field(default=UNSET, alias="Update")
    create: Optional[CreateGlobalSecondaryIndexAction] = Field(default=UNSET, alias="Create")
    delete: Optional[DeleteGlobalSecondaryIndexAction] = Field(default=UNSET, alias="Delete")


class GlobalSecondaryIndexUpdateDict(TypedDict):
    update: NotRequired[UpdateGlobalSecondaryIndexActionDict]
    create: NotRequired[CreateGlobalSecondaryIndexActionDict]
    delete: NotRequired[DeleteGlobalSecondaryIndexActionDict]
