from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class VectorAttributeDefinition(SdkBaseModel):
    attribute_name: str = Field(alias="AttributeName")
    """The name of the vector attribute."""


class VectorAttributeDefinitionDict(TypedDict):
    attribute_name: str
