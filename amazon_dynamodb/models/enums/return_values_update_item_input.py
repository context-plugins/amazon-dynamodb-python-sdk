from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ReturnValuesUpdateItemInput(str, Enum):
    """Use ReturnValues if you want to get the item attributes as they appear before or after they are successfully
    updated. For UpdateItem, the valid values are: NONE - If ReturnValues is not specified, or if its value is NONE,
    then nothing is returned. (This setting is the default for ReturnValues.) ALL_OLD - Returns all of the attributes of
    the item, as they appeared before the UpdateItem operation. UPDATED_OLD - Returns only the updated attributes, as
    they appeared before the UpdateItem operation. ALL_NEW - Returns all of the attributes of the item, as they appear
    after the UpdateItem operation."""

    NONE = "NONE"
    ALL_OLD = "ALL_OLD"
    UPDATED_OLD = "UPDATED_OLD"
    ALL_NEW = "ALL_NEW"
    UPDATED_NEW = "UPDATED_NEW"

    __str__ = str.__str__


ReturnValuesUpdateItemInputOrStr: TypeAlias = Annotated[
    ReturnValuesUpdateItemInput | str, open_enum_validator(ReturnValuesUpdateItemInput)
]
