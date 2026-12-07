from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.endpoint_type import EndpointTypeOrStr


class SupportedEndpointType(SdkBaseModel):
    engine_name: Optional[str] = Field(default=UNSET, alias="EngineName")
    """The database engine name. Valid values, depending on the EndpointType, include "mysql", "oracle", "postgres",
    "mariadb", "aurora", "aurora-postgresql", "redshift", "s3", "db2", "db2-zos", "azuredb", "sybase", "dynamodb",
    "mongodb", "kinesis", "kafka", "elasticsearch", "documentdb", "sqlserver", "neptune", and "babelfish"."""

    supports_cdc: Optional[bool] = Field(default=UNSET, alias="SupportsCDC")
    """Indicates if change data capture (CDC) is supported."""

    endpoint_type: Optional[EndpointTypeOrStr] = Field(default=UNSET, alias="EndpointType")
    """The type of endpoint. Valid values are source and target."""

    replication_instance_engine_minimum_version: Optional[str] = Field(
        default=UNSET, alias="ReplicationInstanceEngineMinimumVersion"
    )
    """The earliest DMS engine version that supports this endpoint engine. Note that endpoint engines released with DMS
    versions earlier than 3.1.1 do not return a value for this parameter."""

    engine_display_name: Optional[str] = Field(default=UNSET, alias="EngineDisplayName")
    """The expanded name for the engine name. For example, if the EngineName parameter is "aurora", this value would be
    "Amazon Aurora MySQL"."""


class SupportedEndpointTypeDict(TypedDict):
    engine_name: NotRequired[str]
    supports_cdc: NotRequired[bool]
    endpoint_type: NotRequired[EndpointTypeOrStr]
    replication_instance_engine_minimum_version: NotRequired[str]
    engine_display_name: NotRequired[str]
