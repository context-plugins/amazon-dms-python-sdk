from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_provider_settings import DataProviderSettings, DataProviderSettingsDict
from .tag_model import TagModel, TagModelDict


class CreateDataProviderMessage(SdkBaseModel):
    data_provider_name: Optional[str] = Field(default=UNSET, alias="DataProviderName")
    """A user-friendly name for the data provider."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A user-friendly description of the data provider."""

    engine: str = Field(alias="Engine")
    """The type of database engine for the data provider. Valid values: aurora, aurora-postgresql, db2, db2-zos, docdb,
    mariadb, mongodb, mysql, oracle, postgres, redshift, sqlserver, and sybase. A value of aurora represents Amazon
    Aurora MySQL-Compatible Edition."""

    virtual: Optional[bool] = Field(default=UNSET, alias="Virtual")
    """Indicates whether the data provider is virtual."""

    settings: DataProviderSettings = Field(alias="Settings")
    """Exactly one member is set."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """One or more tags to be assigned to the data provider."""


class CreateDataProviderMessageDict(TypedDict):
    data_provider_name: NotRequired[str]
    description: NotRequired[str]
    engine: str
    virtual: NotRequired[bool]
    settings: DataProviderSettingsDict
    tags: NotRequired[list[TagModelDict]]
