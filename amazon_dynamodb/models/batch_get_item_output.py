from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .consumed_capacity import ConsumedCapacity, ConsumedCapacityDict
from .keys_and_attributes import KeysAndAttributes, KeysAndAttributesDict


class BatchGetItemOutput(SdkBaseModel):
    responses: Optional[dict[str, Any]] = Field(default=UNSET, alias="Responses")
    """A map of table name or table ARN to a list of items. Each object in Responses consists of a table name or ARN,
    along with a map of attribute data consisting of the data type and attribute value."""

    unprocessed_keys: Optional[dict[str, KeysAndAttributes]] = Field(default=UNSET, alias="UnprocessedKeys")
    """A map of tables and their respective keys that were not processed with the current response. The UnprocessedKeys
    value is in the same form as RequestItems, so the value can be provided directly to a subsequent BatchGetItem
    operation. For more information, see RequestItems in the Request Parameters section. Each element consists of: Keys
    - An array of primary key attribute values that define specific items in the table. ProjectionExpression - One or
    more attributes to be retrieved from the table or index. By default, all attributes are returned. If a requested
    attribute is not found, it does no"""

    consumed_capacity: Optional[list[ConsumedCapacity]] = Field(default=UNSET, alias="ConsumedCapacity")
    """The read capacity units consumed by the entire BatchGetItem operation. Each element consists of: TableName - The
    table that consumed the provisioned throughput. CapacityUnits - The total number of capacity units consumed."""


class BatchGetItemOutputDict(TypedDict):
    responses: NotRequired[dict[str, Any]]
    unprocessed_keys: NotRequired[dict[str, KeysAndAttributesDict]]
    consumed_capacity: NotRequired[list[ConsumedCapacityDict]]
