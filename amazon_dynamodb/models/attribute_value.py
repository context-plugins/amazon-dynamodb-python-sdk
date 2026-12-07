from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AttributeValue(SdkBaseModel):
    """Exactly one member is set."""

    s: Optional[str] = Field(default=UNSET, alias="S")
    """An attribute of type String. For example: "S": "Hello"
    """

    n: Optional[str] = Field(default=UNSET, alias="N")
    """An attribute of type Number. For example: "N": "123.45" Numbers are sent across the network to DynamoDB as
    strings, to maximize compatibility across languages and libraries. However, DynamoDB treats them as number type
    attributes for mathematical operations."""

    b: Optional[str] = Field(default=UNSET, alias="B")
    """An attribute of type Binary. For example: "B": "dGhpcyB0ZXh0IGlzIGJhc2U2NC1lbmNvZGVk"
    """

    ss: Optional[list[str]] = Field(default=UNSET, alias="SS")
    """An attribute of type String Set. For example: "SS": ["Giraffe", "Hippo" ,"Zebra"]"""

    ns: Optional[list[str]] = Field(default=UNSET, alias="NS")
    """An attribute of type Number Set. For example: "NS": ["42.2", "-19", "7.5", "3.14"] Numbers are sent across the
    network to DynamoDB as strings, to maximize compatibility across languages and libraries. However, DynamoDB treats
    them as number type attributes for mathematical operations."""

    bs: Optional[list[str]] = Field(default=UNSET, alias="BS")
    """An attribute of type Binary Set. For example: "BS": ["U3Vubnk=", "UmFpbnk=", "U25vd3k="]"""

    m: Optional[dict[str, AttributeValue]] = Field(default=UNSET, alias="M")
    """An attribute of type Map. For example: "M": {"Name": {"S": "Joe"}, "Age": {"N": "35"}}"""

    l_: Optional[list[AttributeValue]] = Field(default=UNSET, alias="L")
    """An attribute of type List. For example: "L": [ {"S": "Cookies"} , {"S": "Coffee"}, {"N": "3.14159"}]"""

    null: Optional[bool] = Field(default=UNSET, alias="NULL")
    """An attribute of type Null. For example: "NULL": true"""

    bool_: Optional[bool] = Field(default=UNSET, alias="BOOL")
    """An attribute of type Boolean. For example: "BOOL": true"""


class AttributeValueDict(TypedDict):
    s: NotRequired[str]
    n: NotRequired[str]
    b: NotRequired[str]
    ss: NotRequired[list[str]]
    ns: NotRequired[list[str]]
    bs: NotRequired[list[str]]
    m: NotRequired[dict[str, AttributeValueDict]]
    l_: NotRequired[list[AttributeValueDict]]
    null: NotRequired[bool]
    bool_: NotRequired[bool]
