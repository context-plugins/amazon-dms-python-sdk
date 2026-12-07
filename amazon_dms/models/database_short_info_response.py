from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DatabaseShortInfoResponse(SdkBaseModel):
    database_id: Optional[str] = Field(default=UNSET, alias="DatabaseId")
    """The ID of a database in a Fleet Advisor collector inventory."""

    database_name: Optional[str] = Field(default=UNSET, alias="DatabaseName")
    """The name of a database in a Fleet Advisor collector inventory."""

    database_ip_address: Optional[str] = Field(default=UNSET, alias="DatabaseIpAddress")
    """The IP address of a database in a Fleet Advisor collector inventory."""

    database_engine: Optional[str] = Field(default=UNSET, alias="DatabaseEngine")
    """The database engine of a database in a Fleet Advisor collector inventory, for example PostgreSQL."""


class DatabaseShortInfoResponseDict(TypedDict):
    database_id: NotRequired[str]
    database_name: NotRequired[str]
    database_ip_address: NotRequired[str]
    database_engine: NotRequired[str]
