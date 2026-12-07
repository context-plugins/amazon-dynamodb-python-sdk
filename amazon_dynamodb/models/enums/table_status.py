from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TableStatus(str, Enum):
    """The current state of the table: CREATING - The table is being created. UPDATING - The table/index configuration
    is being updated. The table/index remains available for data operations when UPDATING. DELETING - The table is being
    deleted. ACTIVE - The table is ready for use. INACCESSIBLE_ENCRYPTION_CREDENTIALS - The KMS key used to encrypt the
    table in inaccessible. Table operations may fail due to failure to use the KMS key. DynamoDB will initiate the table
    archival process when a table's KMS key remains inaccessible for more than seven days. ARCHIVING - The table is
    being archived. Operations"""

    CREATING = "CREATING"
    UPDATING = "UPDATING"
    DELETING = "DELETING"
    ACTIVE = "ACTIVE"
    INACCESSIBLE_ENCRYPTION_CREDENTIALS = "INACCESSIBLE_ENCRYPTION_CREDENTIALS"
    ARCHIVING = "ARCHIVING"
    ARCHIVED = "ARCHIVED"
    REPLICATION_NOT_AUTHORIZED = "REPLICATION_NOT_AUTHORIZED"

    __str__ = str.__str__


TableStatusOrStr: TypeAlias = Annotated[TableStatus | str, open_enum_validator(TableStatus)]
