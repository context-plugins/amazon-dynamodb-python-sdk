from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .condition_check import ConditionCheck, ConditionCheckDict
from .delete import Delete, DeleteDict
from .put import Put, PutDict
from .update import Update, UpdateDict


class TransactWriteItem(SdkBaseModel):
    condition_check: Optional[ConditionCheck] = Field(default=UNSET, alias="ConditionCheck")
    put: Optional[Put] = Field(default=UNSET, alias="Put")
    delete: Optional[Delete] = Field(default=UNSET, alias="Delete")
    update: Optional[Update] = Field(default=UNSET, alias="Update")


class TransactWriteItemDict(TypedDict):
    condition_check: NotRequired[ConditionCheckDict]
    put: NotRequired[PutDict]
    delete: NotRequired[DeleteDict]
    update: NotRequired[UpdateDict]
