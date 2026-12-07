from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .capacity import Capacity, CapacityDict
from .vector_capacity import VectorCapacity, VectorCapacityDict


class ConsumedCapacity(SdkBaseModel):
    table_name: Optional[str] = Field(default=UNSET, alias="TableName")
    """The name of the table that was affected by the operation. If you had specified the Amazon Resource Name (ARN) of
    a table in the input, you'll see the table ARN in the response."""

    capacity_units: Optional[float] = Field(default=UNSET, alias="CapacityUnits")
    """The total number of capacity units consumed by the operation."""

    read_capacity_units: Optional[float] = Field(default=UNSET, alias="ReadCapacityUnits")
    """The total number of read capacity units consumed by the operation."""

    write_capacity_units: Optional[float] = Field(default=UNSET, alias="WriteCapacityUnits")
    """The total number of write capacity units consumed by the operation."""

    table: Optional[Capacity] = Field(default=UNSET, alias="Table")
    local_secondary_indexes: Optional[dict[str, Capacity]] = Field(default=UNSET, alias="LocalSecondaryIndexes")
    """The amount of throughput consumed on each local index affected by the operation."""

    global_secondary_indexes: Optional[dict[str, Capacity]] = Field(default=UNSET, alias="GlobalSecondaryIndexes")
    """The amount of throughput consumed on each global index affected by the operation."""

    vector_indexes: Optional[dict[str, VectorCapacity]] = Field(default=UNSET, alias="VectorIndexes")
    """The amount of throughput consumed on each vector index affected by the operation. Each entry contains
    VectorWriteRequestBytes (for write operations) or VectorSearchRequestBytes (for search operations)."""


class ConsumedCapacityDict(TypedDict):
    table_name: NotRequired[str]
    capacity_units: NotRequired[float]
    read_capacity_units: NotRequired[float]
    write_capacity_units: NotRequired[float]
    table: NotRequired[CapacityDict]
    local_secondary_indexes: NotRequired[dict[str, CapacityDict]]
    global_secondary_indexes: NotRequired[dict[str, CapacityDict]]
    vector_indexes: NotRequired[dict[str, VectorCapacityDict]]
