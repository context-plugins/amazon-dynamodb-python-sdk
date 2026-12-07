from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .attribute_value import AttributeValue, AttributeValueDict
from .enums.conditional_operator_amazon_dynamo_db_items_api import ConditionalOperatorAmazonDynamoDbItemsApiOrStr
from .enums.return_consumed_capacity import ReturnConsumedCapacityOrStr
from .enums.return_item_collection_metrics import ReturnItemCollectionMetricsOrStr
from .enums.return_values_on_condition_check_failure_put_item_input import (
    ReturnValuesOnConditionCheckFailurePutItemInputOrStr,
)
from .enums.return_values_put_item_input import ReturnValuesPutItemInputOrStr
from .expected_attribute_value import ExpectedAttributeValue, ExpectedAttributeValueDict


class PutItemInput(SdkBaseModel):
    table_name: str = Field(alias="TableName")
    """The name of the table to contain the item. You can also provide the Amazon Resource Name (ARN) of the table in
    this parameter."""

    item: dict[str, AttributeValue] = Field(alias="Item")
    """A map of attribute name/value pairs, one for each attribute. Only the primary key attributes are required; you
    can optionally provide other attribute name-value pairs for the item. You must provide all of the attributes for the
    primary key. For example, with a simple primary key, you only need to provide a value for the partition key. For a
    composite primary key, you must provide both values for both the partition key and the sort key. If you specify any
    attributes that are part of an index key, then the data types for those attributes must match those of the schema in
    the table's attribute de"""

    expected: Optional[dict[str, ExpectedAttributeValue]] = Field(default=UNSET, alias="Expected")
    """This is a legacy parameter. Use ConditionExpression instead. For more information, see Expected in the Amazon
    DynamoDB Developer Guide."""

    return_values: Optional[ReturnValuesPutItemInputOrStr] = Field(default=UNSET, alias="ReturnValues")
    """Use ReturnValues if you want to get the item attributes as they appeared before they were updated with the
    PutItem request. For PutItem, the valid values are: NONE - If ReturnValues is not specified, or if its value is
    NONE, then nothing is returned. (This setting is the default for ReturnValues.) ALL_OLD - If PutItem overwrote an
    attribute name-value pair, then the content of the old item is returned. The values returned are strongly
    consistent. There is no additional cost associated with requesting a return value aside from the small network and
    processing overhead of receiving a larger resp"""

    return_consumed_capacity: Optional[ReturnConsumedCapacityOrStr] = Field(
        default=UNSET, alias="ReturnConsumedCapacity"
    )
    return_item_collection_metrics: Optional[ReturnItemCollectionMetricsOrStr] = Field(
        default=UNSET, alias="ReturnItemCollectionMetrics"
    )
    """Determines whether item collection metrics are returned. If set to SIZE, the response includes statistics about
    item collections, if any, that were modified during the operation are returned in the response. If set to NONE (the
    default), no statistics are returned."""

    conditional_operator: Optional[ConditionalOperatorAmazonDynamoDbItemsApiOrStr] = Field(
        default=UNSET, alias="ConditionalOperator"
    )
    """This is a legacy parameter. Use ConditionExpression instead. For more information, see ConditionalOperator in the
    Amazon DynamoDB Developer Guide."""

    condition_expression: Optional[str] = Field(default=UNSET, alias="ConditionExpression")
    """A condition that must be satisfied in order for a conditional PutItem operation to succeed. An expression can
    contain any of the following: Functions: attribute_exists | attribute_not_exists | attribute_type | contains |
    begins_with | size These function names are case-sensitive. Comparison operators: = | <> | | = | BETWEEN | IN
    Logical operators: AND | OR | NOT For more information on condition expressions, see Condition Expressions in the
    Amazon DynamoDB Developer Guide."""

    expression_attribute_names: Optional[dict[str, str]] = Field(default=UNSET, alias="ExpressionAttributeNames")
    """One or more substitution tokens for attribute names in an expression. The following are some use cases for using
    ExpressionAttributeNames: To access an attribute whose name conflicts with a DynamoDB reserved word. To create a
    placeholder for repeating occurrences of an attribute name in an expression. To prevent special characters in an
    attribute name from being misinterpreted in an expression. Use the # character in an expression to dereference an
    attribute name. For example, consider the following attribute name: Percentile The name of this attribute conflicts
    with a reserved word, so it can"""

    expression_attribute_values: Optional[dict[str, AttributeValue]] = Field(
        default=UNSET, alias="ExpressionAttributeValues"
    )
    """One or more values that can be substituted in an expression. Use the : (colon) character in an expression to
    dereference an attribute value. For example, suppose that you wanted to check whether the value of the ProductStatus
    attribute was one of the following: Available | Backordered | Discontinued You would first need to specify
    ExpressionAttributeValues as follows: { ":avail":{"S":"Available"}, ":back":{"S":"Backordered"},
    ":disc":{"S":"Discontinued"} } You could then use these values in an expression, such as this: ProductStatus IN
    (:avail, :back, :disc) For more information on expression"""

    return_values_on_condition_check_failure: Optional[ReturnValuesOnConditionCheckFailurePutItemInputOrStr] = Field(
        default=UNSET, alias="ReturnValuesOnConditionCheckFailure"
    )
    """An optional parameter that returns the item attributes for a PutItem operation that failed a condition check.
    There is no additional cost associated with requesting a return value aside from the small network and processing
    overhead of receiving a larger response. No read capacity units are consumed."""


class PutItemInputDict(TypedDict):
    table_name: str
    item: dict[str, AttributeValueDict]
    expected: NotRequired[dict[str, ExpectedAttributeValueDict]]
    return_values: NotRequired[ReturnValuesPutItemInputOrStr]
    return_consumed_capacity: NotRequired[ReturnConsumedCapacityOrStr]
    return_item_collection_metrics: NotRequired[ReturnItemCollectionMetricsOrStr]
    conditional_operator: NotRequired[ConditionalOperatorAmazonDynamoDbItemsApiOrStr]
    condition_expression: NotRequired[str]
    expression_attribute_names: NotRequired[dict[str, str]]
    expression_attribute_values: NotRequired[dict[str, AttributeValueDict]]
    return_values_on_condition_check_failure: NotRequired[ReturnValuesOnConditionCheckFailurePutItemInputOrStr]
