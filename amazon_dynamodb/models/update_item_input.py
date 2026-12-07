from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .attribute_value import AttributeValue, AttributeValueDict
from .attribute_value_update import AttributeValueUpdate, AttributeValueUpdateDict
from .enums.conditional_operator_amazon_dynamo_db_items_api import ConditionalOperatorAmazonDynamoDbItemsApiOrStr
from .enums.return_consumed_capacity import ReturnConsumedCapacityOrStr
from .enums.return_item_collection_metrics import ReturnItemCollectionMetricsOrStr
from .enums.return_values_on_condition_check_failure_update_item_input import (
    ReturnValuesOnConditionCheckFailureUpdateItemInputOrStr,
)
from .enums.return_values_update_item_input import ReturnValuesUpdateItemInputOrStr
from .expected_attribute_value import ExpectedAttributeValue, ExpectedAttributeValueDict


class UpdateItemInput(SdkBaseModel):
    table_name: str = Field(alias="TableName")
    """The name of the table containing the item to update. You can also provide the Amazon Resource Name (ARN) of the
    table in this parameter."""

    key: dict[str, AttributeValue] = Field(alias="Key")
    """The primary key of the item to be updated. Each element consists of an attribute name and a value for that
    attribute. For the primary key, you must provide all of the attributes. For example, with a simple primary key, you
    only need to provide a value for the partition key. For a composite primary key, you must provide values for both
    the partition key and the sort key."""

    attribute_updates: Optional[dict[str, AttributeValueUpdate]] = Field(default=UNSET, alias="AttributeUpdates")
    """This is a legacy parameter. Use UpdateExpression instead. For more information, see AttributeUpdates in the
    Amazon DynamoDB Developer Guide."""

    expected: Optional[dict[str, ExpectedAttributeValue]] = Field(default=UNSET, alias="Expected")
    """This is a legacy parameter. Use ConditionExpression instead. For more information, see Expected in the Amazon
    DynamoDB Developer Guide."""

    conditional_operator: Optional[ConditionalOperatorAmazonDynamoDbItemsApiOrStr] = Field(
        default=UNSET, alias="ConditionalOperator"
    )
    """This is a legacy parameter. Use ConditionExpression instead. For more information, see ConditionalOperator in the
    Amazon DynamoDB Developer Guide."""

    return_values: Optional[ReturnValuesUpdateItemInputOrStr] = Field(default=UNSET, alias="ReturnValues")
    """Use ReturnValues if you want to get the item attributes as they appear before or after they are successfully
    updated. For UpdateItem, the valid values are: NONE - If ReturnValues is not specified, or if its value is NONE,
    then nothing is returned. (This setting is the default for ReturnValues.) ALL_OLD - Returns all of the attributes of
    the item, as they appeared before the UpdateItem operation. UPDATED_OLD - Returns only the updated attributes, as
    they appeared before the UpdateItem operation. ALL_NEW - Returns all of the attributes of the item, as they appear
    after the UpdateItem operation."""

    return_consumed_capacity: Optional[ReturnConsumedCapacityOrStr] = Field(
        default=UNSET, alias="ReturnConsumedCapacity"
    )
    return_item_collection_metrics: Optional[ReturnItemCollectionMetricsOrStr] = Field(
        default=UNSET, alias="ReturnItemCollectionMetrics"
    )
    """Determines whether item collection metrics are returned. If set to SIZE, the response includes statistics about
    item collections, if any, that were modified during the operation are returned in the response. If set to NONE (the
    default), no statistics are returned."""

    update_expression: Optional[str] = Field(default=UNSET, alias="UpdateExpression")
    """An expression that defines one or more attributes to be updated, the action to be performed on them, and new
    values for them. The following action values are available for UpdateExpression. SET - Adds one or more attributes
    and values to an item. If any of these attributes already exist, they are replaced by the new values. You can also
    use SET to add or subtract from an attribute that is of type Number. For example: SET myNum = myNum + :val SET
    supports the following functions: if_not_exists (path, operand) - if the item does not contain an attribute at the
    specified path, then if_not_exists"""

    condition_expression: Optional[str] = Field(default=UNSET, alias="ConditionExpression")
    """A condition that must be satisfied in order for a conditional update to succeed. An expression can contain any of
    the following: Functions: attribute_exists | attribute_not_exists | attribute_type | contains | begins_with | size
    These function names are case-sensitive. Comparison operators: = | <> | | = | BETWEEN | IN Logical operators: AND |
    OR | NOT For more information about condition expressions, see Specifying Conditions in the Amazon DynamoDB
    Developer Guide."""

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

    return_values_on_condition_check_failure: Optional[ReturnValuesOnConditionCheckFailureUpdateItemInputOrStr] = Field(
        default=UNSET, alias="ReturnValuesOnConditionCheckFailure"
    )
    """An optional parameter that returns the item attributes for an UpdateItem operation that failed a condition check.
    There is no additional cost associated with requesting a return value aside from the small network and processing
    overhead of receiving a larger response. No read capacity units are consumed."""


class UpdateItemInputDict(TypedDict):
    table_name: str
    key: dict[str, AttributeValueDict]
    attribute_updates: NotRequired[dict[str, AttributeValueUpdateDict]]
    expected: NotRequired[dict[str, ExpectedAttributeValueDict]]
    conditional_operator: NotRequired[ConditionalOperatorAmazonDynamoDbItemsApiOrStr]
    return_values: NotRequired[ReturnValuesUpdateItemInputOrStr]
    return_consumed_capacity: NotRequired[ReturnConsumedCapacityOrStr]
    return_item_collection_metrics: NotRequired[ReturnItemCollectionMetricsOrStr]
    update_expression: NotRequired[str]
    condition_expression: NotRequired[str]
    expression_attribute_names: NotRequired[dict[str, str]]
    expression_attribute_values: NotRequired[dict[str, AttributeValueDict]]
    return_values_on_condition_check_failure: NotRequired[ReturnValuesOnConditionCheckFailureUpdateItemInputOrStr]
