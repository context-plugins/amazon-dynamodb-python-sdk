from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Select(str, Enum):
    """The attributes to be returned in the result. You can retrieve all item attributes, specific item attributes, the
    count of matching items, or in the case of an index, some or all of the attributes projected into the index.
    ALL_ATTRIBUTES - Returns all of the item attributes from the specified table or index. If you query a local
    secondary index, then for each matching item in the index, DynamoDB fetches the entire item from the parent table.
    If the index is configured to project all item attributes, then all of the data can be obtained from the local
    secondary index, and no fetching is required"""

    ALL_ATTRIBUTES = "ALL_ATTRIBUTES"
    ALL_PROJECTED_ATTRIBUTES = "ALL_PROJECTED_ATTRIBUTES"
    SPECIFIC_ATTRIBUTES = "SPECIFIC_ATTRIBUTES"
    COUNT = "COUNT"

    __str__ = str.__str__


SelectOrStr: TypeAlias = Annotated[Select | str, open_enum_validator(Select)]
