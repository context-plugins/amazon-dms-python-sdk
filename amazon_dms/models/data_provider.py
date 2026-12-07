from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .data_provider_settings import DataProviderSettings, DataProviderSettingsDict


class DataProvider(SdkBaseModel):
    data_provider_name: Optional[str] = Field(default=UNSET, alias="DataProviderName")
    """The name of the data provider."""

    data_provider_arn: Optional[str] = Field(default=UNSET, alias="DataProviderArn")
    """The Amazon Resource Name (ARN) string that uniquely identifies the data provider."""

    data_provider_creation_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="DataProviderCreationTime")
    """The time the data provider was created."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description of the data provider. Descriptions can have up to 31 characters. A description can contain only
    ASCII letters, digits, and hyphens ('-'). Also, it can't end with a hyphen or contain two consecutive hyphens, and
    can only begin with a letter."""

    engine: Optional[str] = Field(default=UNSET, alias="Engine")
    """The type of database engine for the data provider. Valid values: aurora, aurora-postgresql, db2, db2-zos, docdb,
    mariadb, mongodb, mysql, oracle, postgres, redshift, sqlserver, and sybase. A value of aurora represents Amazon
    Aurora MySQL-Compatible Edition."""

    virtual: Optional[bool] = Field(default=UNSET, alias="Virtual")
    """Indicates whether the data provider is virtual."""

    settings: Optional[DataProviderSettings] = Field(default=UNSET, alias="Settings")
    """Exactly one member is set."""


class DataProviderDict(TypedDict):
    data_provider_name: NotRequired[str]
    data_provider_arn: NotRequired[str]
    data_provider_creation_time: NotRequired[RFC3339DateTime]
    description: NotRequired[str]
    engine: NotRequired[str]
    virtual: NotRequired[bool]
    settings: NotRequired[DataProviderSettingsDict]
