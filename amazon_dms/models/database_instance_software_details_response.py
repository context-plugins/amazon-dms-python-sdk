from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DatabaseInstanceSoftwareDetailsResponse(SdkBaseModel):
    engine: Optional[str] = Field(default=UNSET, alias="Engine")
    """The database engine of a database in a Fleet Advisor collector inventory, for example Microsoft SQL Server."""

    engine_version: Optional[str] = Field(default=UNSET, alias="EngineVersion")
    """The database engine version of a database in a Fleet Advisor collector inventory, for example 2019."""

    engine_edition: Optional[str] = Field(default=UNSET, alias="EngineEdition")
    """The database engine edition of a database in a Fleet Advisor collector inventory, for example Express."""

    service_pack: Optional[str] = Field(default=UNSET, alias="ServicePack")
    """The service pack level of the database."""

    support_level: Optional[str] = Field(default=UNSET, alias="SupportLevel")
    """The support level of the database, for example Mainstream support."""

    os_architecture: Optional[int] = Field(default=UNSET, alias="OsArchitecture")
    """The operating system architecture of the database."""

    tooltip: Optional[str] = Field(default=UNSET, alias="Tooltip")
    """Information about the database engine software, for example Mainstream support ends on November 14th, 2024."""


class DatabaseInstanceSoftwareDetailsResponseDict(TypedDict):
    engine: NotRequired[str]
    engine_version: NotRequired[str]
    engine_edition: NotRequired[str]
    service_pack: NotRequired[str]
    support_level: NotRequired[str]
    os_architecture: NotRequired[int]
    tooltip: NotRequired[str]
