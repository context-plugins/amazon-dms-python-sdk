from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_provider_settings import DataProviderSettings, DataProviderSettingsDict


class ModifyDataProviderMessage(SdkBaseModel):
    data_provider_identifier: str = Field(alias="DataProviderIdentifier")
    """The identifier of the data provider. Identifiers must begin with a letter and must contain only ASCII letters,
    digits, and hyphens. They can't end with a hyphen, or contain two consecutive hyphens."""

    data_provider_name: Optional[str] = Field(default=UNSET, alias="DataProviderName")
    """The name of the data provider."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A user-friendly description of the data provider."""

    engine: Optional[str] = Field(default=UNSET, alias="Engine")
    """The type of database engine for the data provider. Valid values: aurora, aurora-postgresql, db2, db2-zos, docdb,
    mariadb, mongodb, mysql, oracle, postgres, redshift, sqlserver, and sybase. A value of aurora represents Amazon
    Aurora MySQL-Compatible Edition."""

    virtual: Optional[bool] = Field(default=UNSET, alias="Virtual")
    """Indicates whether the data provider is virtual."""

    exact_settings: Optional[bool] = Field(default=UNSET, alias="ExactSettings")
    """If this attribute is Y, the current call to ModifyDataProvider replaces all existing data provider settings with
    the exact settings that you specify in this call. If this attribute is N, the current call to ModifyDataProvider
    does two things: It replaces any data provider settings that already exist with new values, for settings with the
    same names. It creates new data provider settings that you specify in the call, for settings with different
    names."""

    settings: Optional[DataProviderSettings] = Field(default=UNSET, alias="Settings")
    """Exactly one member is set."""


class ModifyDataProviderMessageDict(TypedDict):
    data_provider_identifier: str
    data_provider_name: NotRequired[str]
    description: NotRequired[str]
    engine: NotRequired[str]
    virtual: NotRequired[bool]
    exact_settings: NotRequired[bool]
    settings: NotRequired[DataProviderSettingsDict]
