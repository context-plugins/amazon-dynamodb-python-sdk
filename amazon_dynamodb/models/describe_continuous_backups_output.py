from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .continuous_backups_description import ContinuousBackupsDescription, ContinuousBackupsDescriptionDict


class DescribeContinuousBackupsOutput(SdkBaseModel):
    continuous_backups_description: Optional[ContinuousBackupsDescription] = Field(
        default=UNSET, alias="ContinuousBackupsDescription"
    )


class DescribeContinuousBackupsOutputDict(TypedDict):
    continuous_backups_description: NotRequired[ContinuousBackupsDescriptionDict]
