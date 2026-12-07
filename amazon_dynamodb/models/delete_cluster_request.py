from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteClusterRequest(SdkBaseModel):
    cluster_name: str = Field(alias="ClusterName")
    """The name of the cluster to be deleted."""


class DeleteClusterRequestDict(TypedDict):
    cluster_name: str
