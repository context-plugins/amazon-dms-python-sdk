from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RedshiftDataProviderSettings(SdkBaseModel):
    server_name: Optional[str] = Field(default=UNSET, alias="ServerName")
    """The name of the Amazon Redshift server."""

    port: Optional[int] = Field(default=UNSET, alias="Port")
    """The port value for the Amazon Redshift data provider."""

    database_name: Optional[str] = Field(default=UNSET, alias="DatabaseName")
    """The database name on the Amazon Redshift data provider."""

    s3_path: Optional[str] = Field(default=UNSET, alias="S3Path")
    """The path for the Amazon S3 bucket that the application uses for accessing the user-defined schema."""

    s3_access_role_arn: Optional[str] = Field(default=UNSET, alias="S3AccessRoleArn")
    """The ARN for the role the application uses to access its Amazon S3 bucket."""


class RedshiftDataProviderSettingsDict(TypedDict):
    server_name: NotRequired[str]
    port: NotRequired[int]
    database_name: NotRequired[str]
    s3_path: NotRequired[str]
    s3_access_role_arn: NotRequired[str]
