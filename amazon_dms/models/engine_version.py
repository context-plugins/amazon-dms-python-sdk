from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.release_status_aws_database_migration_service_operations_api import (
    ReleaseStatusAwsDatabaseMigrationServiceOperationsApiOrStr,
)


class EngineVersion(SdkBaseModel):
    version: Optional[str] = Field(default=UNSET, alias="Version")
    """The version number of the replication instance."""

    lifecycle: Optional[str] = Field(default=UNSET, alias="Lifecycle")
    """The lifecycle status of the replication instance version. Valid values are DEPRECATED, DEFAULT_VERSION, and
    ACTIVE."""

    release_status: Optional[ReleaseStatusAwsDatabaseMigrationServiceOperationsApiOrStr] = Field(
        default=UNSET, alias="ReleaseStatus"
    )
    """The release status of the replication instance version."""

    launch_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LaunchDate")
    """The date when the replication instance version became publicly available."""

    auto_upgrade_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="AutoUpgradeDate")
    """The date when the replication instance will be automatically upgraded. This setting only applies if the
    auto-minor-version setting is enabled."""

    deprecation_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="DeprecationDate")
    """The date when the replication instance version will be deprecated and can no longer be requested."""

    force_upgrade_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="ForceUpgradeDate")
    """The date when the replication instance will have a version upgrade forced."""

    available_upgrades: Optional[list[str]] = Field(default=UNSET, alias="AvailableUpgrades")
    """The list of valid replication instance versions that you can upgrade to."""


class EngineVersionDict(TypedDict):
    version: NotRequired[str]
    lifecycle: NotRequired[str]
    release_status: NotRequired[ReleaseStatusAwsDatabaseMigrationServiceOperationsApiOrStr]
    launch_date: NotRequired[RFC3339DateTime]
    auto_upgrade_date: NotRequired[RFC3339DateTime]
    deprecation_date: NotRequired[RFC3339DateTime]
    force_upgrade_date: NotRequired[RFC3339DateTime]
    available_upgrades: NotRequired[list[str]]
