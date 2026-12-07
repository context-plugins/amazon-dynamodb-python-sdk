from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class NodeTypeSpecificValue(SdkBaseModel):
    node_type: Optional[str] = Field(default=UNSET, alias="NodeType")
    """A node type to which the parameter value applies."""

    value: Optional[str] = Field(default=UNSET, alias="Value")
    """The parameter value for this node type."""


class NodeTypeSpecificValueDict(TypedDict):
    node_type: NotRequired[str]
    value: NotRequired[str]
