from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class GlobalTableSettingsReplicationModeAmazonDynamoDbTablesApi(str, Enum):
    """Controls the settings synchronization mode for the global table. For multi-account global tables, this parameter
    is required and the only supported value is ENABLED. For same-account global tables, this parameter is set to
    ENABLED_WITH_OVERRIDES."""

    ENABLED = "ENABLED"
    DISABLED = "DISABLED"
    ENABLED_WITH_OVERRIDES = "ENABLED_WITH_OVERRIDES"

    __str__ = str.__str__


GlobalTableSettingsReplicationModeAmazonDynamoDbTablesApiOrStr: TypeAlias = Annotated[
    GlobalTableSettingsReplicationModeAmazonDynamoDbTablesApi | str,
    open_enum_validator(GlobalTableSettingsReplicationModeAmazonDynamoDbTablesApi),
]
