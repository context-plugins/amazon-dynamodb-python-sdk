from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.return_consumed_capacity_execute_transaction_input import ReturnConsumedCapacityExecuteTransactionInputOrStr
from .parameterized_statement import ParameterizedStatement, ParameterizedStatementDict


class ExecuteTransactionInput(SdkBaseModel):
    transact_statements: list[ParameterizedStatement] = Field(alias="TransactStatements")
    """The list of PartiQL statements representing the transaction to run."""

    client_request_token: Optional[str] = Field(default=UNSET, alias="ClientRequestToken")
    """Set this value to get remaining results, if NextToken was returned in the statement response."""

    return_consumed_capacity: Optional[ReturnConsumedCapacityExecuteTransactionInputOrStr] = Field(
        default=UNSET, alias="ReturnConsumedCapacity"
    )
    """Determines the level of detail about either provisioned or on-demand throughput consumption that is returned in
    the response. For more information, see TransactGetItems and TransactWriteItems."""


class ExecuteTransactionInputDict(TypedDict):
    transact_statements: list[ParameterizedStatementDict]
    client_request_token: NotRequired[str]
    return_consumed_capacity: NotRequired[ReturnConsumedCapacityExecuteTransactionInputOrStr]
