from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type import TypeOrStr


class EndpointSetting(SdkBaseModel):
    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name that you want to give the endpoint settings."""

    type_: Optional[TypeOrStr] = Field(default=UNSET, alias="Type")
    """The type of endpoint. Valid values are source and target."""

    enum_values: Optional[list[str]] = Field(default=UNSET, alias="EnumValues")
    """Enumerated values to use for this endpoint."""

    sensitive: Optional[bool] = Field(default=UNSET, alias="Sensitive")
    """A value that marks this endpoint setting as sensitive."""

    units: Optional[str] = Field(default=UNSET, alias="Units")
    """The unit of measure for this endpoint setting."""

    applicability: Optional[str] = Field(default=UNSET, alias="Applicability")
    """The relevance or validity of an endpoint setting for an engine name and its endpoint type."""

    int_value_min: Optional[int] = Field(default=UNSET, alias="IntValueMin")
    """The minimum value of an endpoint setting that is of type int."""

    int_value_max: Optional[int] = Field(default=UNSET, alias="IntValueMax")
    """The maximum value of an endpoint setting that is of type int."""

    default_value: Optional[str] = Field(default=UNSET, alias="DefaultValue")
    """The default value of the endpoint setting if no value is specified using CreateEndpoint or ModifyEndpoint."""


class EndpointSettingDict(TypedDict):
    name: NotRequired[str]
    type_: NotRequired[TypeOrStr]
    enum_values: NotRequired[list[str]]
    sensitive: NotRequired[bool]
    units: NotRequired[str]
    applicability: NotRequired[str]
    int_value_min: NotRequired[int]
    int_value_max: NotRequired[int]
    default_value: NotRequired[str]
