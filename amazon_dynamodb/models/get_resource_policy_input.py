from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetResourcePolicyInput(SdkBaseModel):
    resource_arn: str = Field(alias="ResourceArn")
    """The Amazon Resource Name (ARN) of the DynamoDB resource to which the policy is attached. The resources you can
    specify include tables and streams."""


class GetResourcePolicyInputDict(TypedDict):
    resource_arn: str
