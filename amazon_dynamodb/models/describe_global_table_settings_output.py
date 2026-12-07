from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .replica_settings_description import ReplicaSettingsDescription, ReplicaSettingsDescriptionDict


class DescribeGlobalTableSettingsOutput(SdkBaseModel):
    global_table_name: Optional[str] = Field(default=UNSET, alias="GlobalTableName")
    """The name of the global table."""

    replica_settings: Optional[list[ReplicaSettingsDescription]] = Field(default=UNSET, alias="ReplicaSettings")
    """The Region-specific settings for the global table."""


class DescribeGlobalTableSettingsOutputDict(TypedDict):
    global_table_name: NotRequired[str]
    replica_settings: NotRequired[list[ReplicaSettingsDescriptionDict]]
