from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.migration_type_describe_applicable_individual_assessments_message import (
    MigrationTypeDescribeApplicableIndividualAssessmentsMessageOrStr,
)


class DescribeApplicableIndividualAssessmentsMessage(SdkBaseModel):
    replication_task_arn: Optional[str] = Field(default=UNSET, alias="ReplicationTaskArn")
    """Amazon Resource Name (ARN) of a migration task on which you want to base the default list of individual
    assessments."""

    replication_instance_arn: Optional[str] = Field(default=UNSET, alias="ReplicationInstanceArn")
    """ARN of a replication instance on which you want to base the default list of individual assessments."""

    replication_config_arn: Optional[str] = Field(default=UNSET, alias="ReplicationConfigArn")
    """Amazon Resource Name (ARN) of a serverless replication on which you want to base the default list of individual
    assessments."""

    source_engine_name: Optional[str] = Field(default=UNSET, alias="SourceEngineName")
    """Name of a database engine that the specified replication instance supports as a source."""

    target_engine_name: Optional[str] = Field(default=UNSET, alias="TargetEngineName")
    """Name of a database engine that the specified replication instance supports as a target."""

    migration_type: Optional[MigrationTypeDescribeApplicableIndividualAssessmentsMessageOrStr] = Field(
        default=UNSET, alias="MigrationType"
    )
    """Name of the migration type that each provided individual assessment must support."""

    max_records: Optional[int] = Field(default=UNSET, alias="MaxRecords")
    """Maximum number of records to include in the response. If more records exist than the specified MaxRecords value,
    a pagination token called a marker is included in the response so that the remaining results can be retrieved."""

    marker: Optional[str] = Field(default=UNSET, alias="Marker")
    """Optional pagination token provided by a previous request. If this parameter is specified, the response includes
    only records beyond the marker, up to the value specified by MaxRecords."""


class DescribeApplicableIndividualAssessmentsMessageDict(TypedDict):
    replication_task_arn: NotRequired[str]
    replication_instance_arn: NotRequired[str]
    replication_config_arn: NotRequired[str]
    source_engine_name: NotRequired[str]
    target_engine_name: NotRequired[str]
    migration_type: NotRequired[MigrationTypeDescribeApplicableIndividualAssessmentsMessageOrStr]
    max_records: NotRequired[int]
    marker: NotRequired[str]
