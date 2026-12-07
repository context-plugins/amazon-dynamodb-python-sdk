from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.attribute_type import AttributeTypeOrStr


class AttributeDefinition(SdkBaseModel):
    attribute_name: str = Field(alias="AttributeName")
    """A name for the attribute."""

    attribute_type: AttributeTypeOrStr = Field(alias="AttributeType")
    """The data type for the attribute, where: S - the attribute is of type String N - the attribute is of type Number B
    - the attribute is of type Binary"""


class AttributeDefinitionDict(TypedDict):
    attribute_name: str
    attribute_type: AttributeTypeOrStr
