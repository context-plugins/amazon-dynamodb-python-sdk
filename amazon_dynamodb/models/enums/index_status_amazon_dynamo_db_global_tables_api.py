from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class IndexStatusAmazonDynamoDbGlobalTablesApi(str, Enum):
    """The current status of the global secondary index: CREATING - The global secondary index is being created.
    UPDATING - The global secondary index is being updated. DELETING - The global secondary index is being deleted.
    ACTIVE - The global secondary index is ready for use."""

    CREATING = "CREATING"
    UPDATING = "UPDATING"
    DELETING = "DELETING"
    ACTIVE = "ACTIVE"

    __str__ = str.__str__


IndexStatusAmazonDynamoDbGlobalTablesApiOrStr: TypeAlias = Annotated[
    IndexStatusAmazonDynamoDbGlobalTablesApi | str, open_enum_validator(IndexStatusAmazonDynamoDbGlobalTablesApi)
]
