from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.change_type import ChangeTypeOrStr
from .enums.is_modifiable import IsModifiableOrStr
from .enums.parameter_type import ParameterTypeOrStr
from .node_type_specific_value import NodeTypeSpecificValue, NodeTypeSpecificValueDict


class Parameter(SdkBaseModel):
    parameter_name: Optional[str] = Field(default=UNSET, alias="ParameterName")
    """The name of the parameter."""

    parameter_type: Optional[ParameterTypeOrStr] = Field(default=UNSET, alias="ParameterType")
    """Determines whether the parameter can be applied to any nodes, or only nodes of a particular type."""

    parameter_value: Optional[str] = Field(default=UNSET, alias="ParameterValue")
    """The value for the parameter."""

    node_type_specific_values: Optional[list[NodeTypeSpecificValue]] = Field(
        default=UNSET, alias="NodeTypeSpecificValues"
    )
    """A list of node types, and specific parameter values for each node."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description of the parameter"""

    source: Optional[str] = Field(default=UNSET, alias="Source")
    """How the parameter is defined. For example, system denotes a system-defined parameter."""

    data_type: Optional[str] = Field(default=UNSET, alias="DataType")
    """The data type of the parameter. For example, integer:"""

    allowed_values: Optional[str] = Field(default=UNSET, alias="AllowedValues")
    """A range of values within which the parameter can be set."""

    is_modifiable: Optional[IsModifiableOrStr] = Field(default=UNSET, alias="IsModifiable")
    """Whether the customer is allowed to modify the parameter."""

    change_type: Optional[ChangeTypeOrStr] = Field(default=UNSET, alias="ChangeType")
    """The conditions under which changes to this parameter can be applied. For example, requires-reboot indicates that
    a new value for this parameter will only take effect if a node is rebooted."""


class ParameterDict(TypedDict):
    parameter_name: NotRequired[str]
    parameter_type: NotRequired[ParameterTypeOrStr]
    parameter_value: NotRequired[str]
    node_type_specific_values: NotRequired[list[NodeTypeSpecificValueDict]]
    description: NotRequired[str]
    source: NotRequired[str]
    data_type: NotRequired[str]
    allowed_values: NotRequired[str]
    is_modifiable: NotRequired[IsModifiableOrStr]
    change_type: NotRequired[ChangeTypeOrStr]
