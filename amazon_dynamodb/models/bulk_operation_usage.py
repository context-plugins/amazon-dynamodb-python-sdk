from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bulk_operation_bytes import BulkOperationBytes, BulkOperationBytesDict
from .bulk_operation_vector_bytes import BulkOperationVectorBytes, BulkOperationVectorBytesDict


class BulkOperationUsage(SdkBaseModel):
    table_name: Optional[str] = Field(default=UNSET, alias="TableName")
    """The name or ARN of the table associated with the reported usage."""

    bulk_put_bytes: Optional[int] = Field(default=UNSET, alias="BulkPutBytes")
    """The total number of bulk put bytes used by the operation. This value excludes bulk put vector bytes."""

    table: Optional[BulkOperationBytes] = Field(default=UNSET, alias="Table")
    local_secondary_indexes: Optional[dict[str, BulkOperationBytes]] = Field(
        default=UNSET, alias="LocalSecondaryIndexes"
    )
    """The bulk put bytes used on each local secondary index affected by the operation, keyed by index name."""

    global_secondary_indexes: Optional[dict[str, BulkOperationBytes]] = Field(
        default=UNSET, alias="GlobalSecondaryIndexes"
    )
    """The bulk put bytes used on each global secondary index affected by the operation, keyed by index name."""

    vector_indexes: Optional[dict[str, BulkOperationVectorBytes]] = Field(default=UNSET, alias="VectorIndexes")
    """The bulk put vector bytes used on each vector index affected by the operation, keyed by index name."""


class BulkOperationUsageDict(TypedDict):
    table_name: NotRequired[str]
    bulk_put_bytes: NotRequired[int]
    table: NotRequired[BulkOperationBytesDict]
    local_secondary_indexes: NotRequired[dict[str, BulkOperationBytesDict]]
    global_secondary_indexes: NotRequired[dict[str, BulkOperationBytesDict]]
    vector_indexes: NotRequired[dict[str, BulkOperationVectorBytesDict]]
