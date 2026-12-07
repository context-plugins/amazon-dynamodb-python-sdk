from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cluster import Cluster, ClusterDict


class RebootNodeResponse(SdkBaseModel):
    cluster: Optional[Cluster] = Field(default=UNSET, alias="Cluster")


class RebootNodeResponseDict(TypedDict):
    cluster: NotRequired[ClusterDict]
