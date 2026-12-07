from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .doc_db_data_provider_settings import DocDbDataProviderSettings, DocDbDataProviderSettingsDict
from .ibm_db2_luw_data_provider_settings import IbmDb2LuwDataProviderSettings, IbmDb2LuwDataProviderSettingsDict
from .ibm_db2_zos_data_provider_settings import IbmDb2ZOsDataProviderSettings, IbmDb2ZOsDataProviderSettingsDict
from .maria_db_data_provider_settings import MariaDbDataProviderSettings, MariaDbDataProviderSettingsDict
from .microsoft_sql_server_data_provider_settings import (
    MicrosoftSqlServerDataProviderSettings,
    MicrosoftSqlServerDataProviderSettingsDict,
)
from .mongo_db_data_provider_settings import MongoDbDataProviderSettings, MongoDbDataProviderSettingsDict
from .my_sql_data_provider_settings import MySqlDataProviderSettings, MySqlDataProviderSettingsDict
from .oracle_data_provider_settings import OracleDataProviderSettings, OracleDataProviderSettingsDict
from .postgre_sql_data_provider_settings import PostgreSqlDataProviderSettings, PostgreSqlDataProviderSettingsDict
from .redshift_data_provider_settings import RedshiftDataProviderSettings, RedshiftDataProviderSettingsDict
from .sybase_ase_data_provider_settings import SybaseAseDataProviderSettings, SybaseAseDataProviderSettingsDict


class DataProviderSettings(SdkBaseModel):
    """Exactly one member is set."""

    redshift_settings: Optional[RedshiftDataProviderSettings] = Field(default=UNSET, alias="RedshiftSettings")
    postgre_sql_settings: Optional[PostgreSqlDataProviderSettings] = Field(default=UNSET, alias="PostgreSqlSettings")
    my_sql_settings: Optional[MySqlDataProviderSettings] = Field(default=UNSET, alias="MySqlSettings")
    oracle_settings: Optional[OracleDataProviderSettings] = Field(default=UNSET, alias="OracleSettings")
    sybase_ase_settings: Optional[SybaseAseDataProviderSettings] = Field(default=UNSET, alias="SybaseAseSettings")
    microsoft_sql_server_settings: Optional[MicrosoftSqlServerDataProviderSettings] = Field(
        default=UNSET, alias="MicrosoftSqlServerSettings"
    )
    doc_db_settings: Optional[DocDbDataProviderSettings] = Field(default=UNSET, alias="DocDbSettings")
    maria_db_settings: Optional[MariaDbDataProviderSettings] = Field(default=UNSET, alias="MariaDbSettings")
    ibm_db2_luw_settings: Optional[IbmDb2LuwDataProviderSettings] = Field(default=UNSET, alias="IbmDb2LuwSettings")
    ibm_db2z_os_settings: Optional[IbmDb2ZOsDataProviderSettings] = Field(default=UNSET, alias="IbmDb2zOsSettings")
    mongo_db_settings: Optional[MongoDbDataProviderSettings] = Field(default=UNSET, alias="MongoDbSettings")


class DataProviderSettingsDict(TypedDict):
    redshift_settings: NotRequired[RedshiftDataProviderSettingsDict]
    postgre_sql_settings: NotRequired[PostgreSqlDataProviderSettingsDict]
    my_sql_settings: NotRequired[MySqlDataProviderSettingsDict]
    oracle_settings: NotRequired[OracleDataProviderSettingsDict]
    sybase_ase_settings: NotRequired[SybaseAseDataProviderSettingsDict]
    microsoft_sql_server_settings: NotRequired[MicrosoftSqlServerDataProviderSettingsDict]
    doc_db_settings: NotRequired[DocDbDataProviderSettingsDict]
    maria_db_settings: NotRequired[MariaDbDataProviderSettingsDict]
    ibm_db2_luw_settings: NotRequired[IbmDb2LuwDataProviderSettingsDict]
    ibm_db2z_os_settings: NotRequired[IbmDb2ZOsDataProviderSettingsDict]
    mongo_db_settings: NotRequired[MongoDbDataProviderSettingsDict]
