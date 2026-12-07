from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .attribute_value import AttributeValue, AttributeValueDict
from .enums.return_consumed_capacity import ReturnConsumedCapacityOrStr
from .enums.return_values_on_condition_check_failure_amazon_dynamo_db_queries_api import (
    ReturnValuesOnConditionCheckFailureAmazonDynamoDbQueriesApiOrStr,
)


class ExecuteStatementInput(SdkBaseModel):
    statement: str = Field(alias="Statement")
    """The PartiQL statement representing the operation to run."""

    parameters: Optional[list[AttributeValue]] = Field(default=UNSET, alias="Parameters")
    """The parameters for the PartiQL statement, if any."""

    consistent_read: Optional[bool] = Field(default=UNSET, alias="ConsistentRead")
    """The consistency of a read operation. If set to true, then a strongly consistent read is used; otherwise, an
    eventually consistent read is used."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """Set this value to get remaining results, if NextToken was returned in the statement response."""

    return_consumed_capacity: Optional[ReturnConsumedCapacityOrStr] = Field(
        default=UNSET, alias="ReturnConsumedCapacity"
    )
    limit: Optional[int] = Field(default=UNSET, alias="Limit")
    """The maximum number of items to evaluate (not necessarily the number of matching items). If DynamoDB processes the
    number of items up to the limit while processing the results, it stops the operation and returns the matching values
    up to that point, along with a key in LastEvaluatedKey to apply in a subsequent operation so you can pick up where
    you left off. Also, if the processed dataset size exceeds 1 MB before DynamoDB reaches this limit, it stops the
    operation and returns the matching values up to the limit, and a key in LastEvaluatedKey to apply in a subsequent
    operation to continue the op"""

    return_values_on_condition_check_failure: Optional[
        ReturnValuesOnConditionCheckFailureAmazonDynamoDbQueriesApiOrStr
    ] = Field(default=UNSET, alias="ReturnValuesOnConditionCheckFailure")
    """An optional parameter that returns the item attributes for an ExecuteStatement operation that failed a condition
    check. There is no additional cost associated with requesting a return value aside from the small network and
    processing overhead of receiving a larger response. No read capacity units are consumed."""


class ExecuteStatementInputDict(TypedDict):
    statement: str
    parameters: NotRequired[list[AttributeValueDict]]
    consistent_read: NotRequired[bool]
    next_token: NotRequired[str]
    return_consumed_capacity: NotRequired[ReturnConsumedCapacityOrStr]
    limit: NotRequired[int]
    return_values_on_condition_check_failure: NotRequired[
        ReturnValuesOnConditionCheckFailureAmazonDynamoDbQueriesApiOrStr
    ]
