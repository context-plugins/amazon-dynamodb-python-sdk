from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cluster import Cluster, ClusterDict


class DescribeClustersResponse(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """Provides an identifier to allow retrieval of paginated results."""

    clusters: Optional[list[Cluster]] = Field(default=UNSET, alias="Clusters")
    """The descriptions of your DAX clusters, in response to a DescribeClusters request."""


class DescribeClustersResponseDict(TypedDict):
    next_token: NotRequired[str]
    clusters: NotRequired[list[ClusterDict]]
