from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .attribute_value import AttributeValue, AttributeValueDict
from .enums.code import CodeOrStr


class BatchStatementError(SdkBaseModel):
    code: Optional[CodeOrStr] = Field(default=UNSET, alias="Code")
    """The error code associated with the failed PartiQL batch statement."""

    message: Optional[str] = Field(default=UNSET, alias="Message")
    """The error message associated with the PartiQL batch response."""

    item: Optional[dict[str, AttributeValue]] = Field(default=UNSET, alias="Item")
    """The item which caused the condition check to fail. This will be set if ReturnValuesOnConditionCheckFailure is
    specified as ALL_OLD."""


class BatchStatementErrorDict(TypedDict):
    code: NotRequired[CodeOrStr]
    message: NotRequired[str]
    item: NotRequired[dict[str, AttributeValueDict]]
