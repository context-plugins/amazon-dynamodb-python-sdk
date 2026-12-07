from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .backup_details import BackupDetails, BackupDetailsDict
from .source_table_details import SourceTableDetails, SourceTableDetailsDict
from .source_table_feature_details import SourceTableFeatureDetails, SourceTableFeatureDetailsDict


class BackupDescription(SdkBaseModel):
    backup_details: Optional[BackupDetails] = Field(default=UNSET, alias="BackupDetails")
    source_table_details: Optional[SourceTableDetails] = Field(default=UNSET, alias="SourceTableDetails")
    source_table_feature_details: Optional[SourceTableFeatureDetails] = Field(
        default=UNSET, alias="SourceTableFeatureDetails"
    )


class BackupDescriptionDict(TypedDict):
    backup_details: NotRequired[BackupDetailsDict]
    source_table_details: NotRequired[SourceTableDetailsDict]
    source_table_feature_details: NotRequired[SourceTableFeatureDetailsDict]
