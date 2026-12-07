from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SchemaShortInfoResponse(SdkBaseModel):
    schema_id: Optional[str] = Field(default=UNSET, alias="SchemaId")
    """The ID of a schema in a Fleet Advisor collector inventory."""

    schema_name: Optional[str] = Field(default=UNSET, alias="SchemaName")
    """The name of a schema in a Fleet Advisor collector inventory."""

    database_id: Optional[str] = Field(default=UNSET, alias="DatabaseId")
    """The ID of a database in a Fleet Advisor collector inventory."""

    database_name: Optional[str] = Field(default=UNSET, alias="DatabaseName")
    """The name of a database in a Fleet Advisor collector inventory."""

    database_ip_address: Optional[str] = Field(default=UNSET, alias="DatabaseIpAddress")
    """The IP address of a database in a Fleet Advisor collector inventory."""


class SchemaShortInfoResponseDict(TypedDict):
    schema_id: NotRequired[str]
    schema_name: NotRequired[str]
    database_id: NotRequired[str]
    database_name: NotRequired[str]
    database_ip_address: NotRequired[str]
