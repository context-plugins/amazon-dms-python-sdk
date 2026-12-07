from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ProcessedObject(SdkBaseModel):
    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the database object."""

    type_: Optional[str] = Field(default=UNSET, alias="Type")
    """The type of the database object. For example, a table, view, procedure, and so on."""

    endpoint_type: Optional[str] = Field(default=UNSET, alias="EndpointType")
    """The type of the data provider. This parameter can store one of the following values: "SOURCE" or "TARGET"."""


class ProcessedObjectDict(TypedDict):
    name: NotRequired[str]
    type_: NotRequired[str]
    endpoint_type: NotRequired[str]
