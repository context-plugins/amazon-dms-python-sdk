from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .collector_short_info_response import CollectorShortInfoResponse, CollectorShortInfoResponseDict
from .database_instance_software_details_response import (
    DatabaseInstanceSoftwareDetailsResponse,
    DatabaseInstanceSoftwareDetailsResponseDict,
)
from .server_short_info_response import ServerShortInfoResponse, ServerShortInfoResponseDict


class DatabaseResponse(SdkBaseModel):
    database_id: Optional[str] = Field(default=UNSET, alias="DatabaseId")
    """The ID of a database in a Fleet Advisor collector inventory."""

    database_name: Optional[str] = Field(default=UNSET, alias="DatabaseName")
    """The name of a database in a Fleet Advisor collector inventory."""

    ip_address: Optional[str] = Field(default=UNSET, alias="IpAddress")
    """The IP address of a database in a Fleet Advisor collector inventory."""

    number_of_schemas: Optional[int] = Field(default=UNSET, alias="NumberOfSchemas")
    """The number of schemas in a Fleet Advisor collector inventory database."""

    server: Optional[ServerShortInfoResponse] = Field(default=UNSET, alias="Server")
    software_details: Optional[DatabaseInstanceSoftwareDetailsResponse] = Field(default=UNSET, alias="SoftwareDetails")
    collectors: Optional[list[CollectorShortInfoResponse]] = Field(default=UNSET, alias="Collectors")
    """A list of collectors associated with the database."""


class DatabaseResponseDict(TypedDict):
    database_id: NotRequired[str]
    database_name: NotRequired[str]
    ip_address: NotRequired[str]
    number_of_schemas: NotRequired[int]
    server: NotRequired[ServerShortInfoResponseDict]
    software_details: NotRequired[DatabaseInstanceSoftwareDetailsResponseDict]
    collectors: NotRequired[list[CollectorShortInfoResponseDict]]
