from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .collector_health_check import CollectorHealthCheck, CollectorHealthCheckDict
from .enums.version_status import VersionStatusOrStr
from .inventory_data import InventoryData, InventoryDataDict


class CollectorResponse(SdkBaseModel):
    collector_referenced_id: Optional[str] = Field(default=UNSET, alias="CollectorReferencedId")
    """The reference ID of the Fleet Advisor collector."""

    collector_name: Optional[str] = Field(default=UNSET, alias="CollectorName")
    """The name of the Fleet Advisor collector ."""

    collector_version: Optional[str] = Field(default=UNSET, alias="CollectorVersion")
    """The version of your Fleet Advisor collector, in semantic versioning format, for example 1.0.2"""

    version_status: Optional[VersionStatusOrStr] = Field(default=UNSET, alias="VersionStatus")
    """Whether the collector version is up to date."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A summary description of the Fleet Advisor collector."""

    s3_bucket_name: Optional[str] = Field(default=UNSET, alias="S3BucketName")
    """The Amazon S3 bucket that the Fleet Advisor collector uses to store inventory metadata."""

    service_access_role_arn: Optional[str] = Field(default=UNSET, alias="ServiceAccessRoleArn")
    """The IAM role that grants permissions to access the specified Amazon S3 bucket."""

    collector_health_check: Optional[CollectorHealthCheck] = Field(default=UNSET, alias="CollectorHealthCheck")
    last_data_received: Optional[str] = Field(default=UNSET, alias="LastDataReceived")
    """The timestamp of the last time the collector received data, in the following format:
    2022-01-24T19:04:02.596113Z"""

    registered_date: Optional[str] = Field(default=UNSET, alias="RegisteredDate")
    """The timestamp when DMS registered the collector, in the following format: 2022-01-24T19:04:02.596113Z"""

    created_date: Optional[str] = Field(default=UNSET, alias="CreatedDate")
    """The timestamp when you created the collector, in the following format: 2022-01-24T19:04:02.596113Z"""

    modified_date: Optional[str] = Field(default=UNSET, alias="ModifiedDate")
    """The timestamp when DMS last modified the collector, in the following format: 2022-01-24T19:04:02.596113Z"""

    inventory_data: Optional[InventoryData] = Field(default=UNSET, alias="InventoryData")


class CollectorResponseDict(TypedDict):
    collector_referenced_id: NotRequired[str]
    collector_name: NotRequired[str]
    collector_version: NotRequired[str]
    version_status: NotRequired[VersionStatusOrStr]
    description: NotRequired[str]
    s3_bucket_name: NotRequired[str]
    service_access_role_arn: NotRequired[str]
    collector_health_check: NotRequired[CollectorHealthCheckDict]
    last_data_received: NotRequired[str]
    registered_date: NotRequired[str]
    created_date: NotRequired[str]
    modified_date: NotRequired[str]
    inventory_data: NotRequired[InventoryDataDict]
