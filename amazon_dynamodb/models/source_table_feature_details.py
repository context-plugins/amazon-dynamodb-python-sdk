from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .global_secondary_index_info import GlobalSecondaryIndexInfo, GlobalSecondaryIndexInfoDict
from .local_secondary_index_info import LocalSecondaryIndexInfo, LocalSecondaryIndexInfoDict
from .sse_description import SseDescription, SseDescriptionDict
from .stream_specification import StreamSpecification, StreamSpecificationDict
from .time_to_live_description import TimeToLiveDescription, TimeToLiveDescriptionDict
from .vector_index_info import VectorIndexInfo, VectorIndexInfoDict


class SourceTableFeatureDetails(SdkBaseModel):
    local_secondary_indexes: Optional[list[LocalSecondaryIndexInfo]] = Field(
        default=UNSET, alias="LocalSecondaryIndexes"
    )
    """Represents the LSI properties for the table when the backup was created. It includes the IndexName, KeySchema and
    Projection for the LSIs on the table at the time of backup."""

    global_secondary_indexes: Optional[list[GlobalSecondaryIndexInfo]] = Field(
        default=UNSET, alias="GlobalSecondaryIndexes"
    )
    """Represents the GSI properties for the table when the backup was created. It includes the IndexName, KeySchema,
    Projection, and ProvisionedThroughput for the GSIs on the table at the time of backup."""

    stream_description: Optional[StreamSpecification] = Field(default=UNSET, alias="StreamDescription")
    time_to_live_description: Optional[TimeToLiveDescription] = Field(default=UNSET, alias="TimeToLiveDescription")
    sse_description: Optional[SseDescription] = Field(default=UNSET, alias="SSEDescription")
    vector_indexes: Optional[list[VectorIndexInfo]] = Field(default=UNSET, alias="VectorIndexes")
    """The vector index properties for the table at the time the backup was created, including the index name, vector
    attribute, dimensions, distance function, search schema, and projection."""


class SourceTableFeatureDetailsDict(TypedDict):
    local_secondary_indexes: NotRequired[list[LocalSecondaryIndexInfoDict]]
    global_secondary_indexes: NotRequired[list[GlobalSecondaryIndexInfoDict]]
    stream_description: NotRequired[StreamSpecificationDict]
    time_to_live_description: NotRequired[TimeToLiveDescriptionDict]
    sse_description: NotRequired[SseDescriptionDict]
    vector_indexes: NotRequired[list[VectorIndexInfoDict]]
