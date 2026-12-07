from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.return_consumed_capacity import ReturnConsumedCapacityOrStr
from .keys_and_attributes import KeysAndAttributes, KeysAndAttributesDict


class BatchGetItemInput(SdkBaseModel):
    request_items: dict[str, KeysAndAttributes] = Field(alias="RequestItems")
    """A map of one or more table names or table ARNs and, for each table, a map that describes one or more items to
    retrieve from that table. Each table name or ARN can be used only once per BatchGetItem request. Each element in the
    map of items to retrieve consists of the following: ConsistentRead - If true, a strongly consistent read is used; if
    false (the default), an eventually consistent read is used. ExpressionAttributeNames - One or more substitution
    tokens for attribute names in the ProjectionExpression parameter. The following are some use cases for using
    ExpressionAttributeNames: To access"""

    return_consumed_capacity: Optional[ReturnConsumedCapacityOrStr] = Field(
        default=UNSET, alias="ReturnConsumedCapacity"
    )


class BatchGetItemInputDict(TypedDict):
    request_items: dict[str, KeysAndAttributesDict]
    return_consumed_capacity: NotRequired[ReturnConsumedCapacityOrStr]
