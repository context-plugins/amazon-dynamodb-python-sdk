from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .attribute_value import AttributeValue, AttributeValueDict
from .consumed_capacity import ConsumedCapacity, ConsumedCapacityDict


class ExecuteStatementOutput(SdkBaseModel):
    items: Optional[list[AttributeValue]] = Field(default=UNSET, alias="Items")
    """If a read operation was used, this property will contain the result of the read operation; a map of attribute
    names and their values. For the write operations this value will be empty."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If the response of a read request exceeds the response payload limit DynamoDB will set this value in the
    response. If set, you can use that this value in the subsequent request to get the remaining results."""

    consumed_capacity: Optional[ConsumedCapacity] = Field(default=UNSET, alias="ConsumedCapacity")
    last_evaluated_key: Optional[dict[str, AttributeValue]] = Field(default=UNSET, alias="LastEvaluatedKey")
    """The primary key of the item where the operation stopped, inclusive of the previous result set. Use this value to
    start a new operation, excluding this value in the new request. If LastEvaluatedKey is empty, then the "last page"
    of results has been processed and there is no more data to be retrieved. If LastEvaluatedKey is not empty, it does
    not necessarily mean that there is more data in the result set. The only way to know when you have reached the end
    of the result set is when LastEvaluatedKey is empty."""


class ExecuteStatementOutputDict(TypedDict):
    items: NotRequired[list[AttributeValueDict]]
    next_token: NotRequired[str]
    consumed_capacity: NotRequired[ConsumedCapacityDict]
    last_evaluated_key: NotRequired[dict[str, AttributeValueDict]]
