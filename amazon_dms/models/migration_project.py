from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .data_provider_descriptor import DataProviderDescriptor, DataProviderDescriptorDict
from .sc_application_attributes import ScApplicationAttributes, ScApplicationAttributesDict


class MigrationProject(SdkBaseModel):
    migration_project_name: Optional[str] = Field(default=UNSET, alias="MigrationProjectName")
    """The name of the migration project."""

    migration_project_arn: Optional[str] = Field(default=UNSET, alias="MigrationProjectArn")
    """The ARN string that uniquely identifies the migration project."""

    migration_project_creation_time: Optional[RFC3339DateTime] = Field(
        default=UNSET, alias="MigrationProjectCreationTime"
    )
    """The time when the migration project was created."""

    source_data_provider_descriptors: Optional[list[DataProviderDescriptor]] = Field(
        default=UNSET, alias="SourceDataProviderDescriptors"
    )
    """Information about the source data provider, including the name or ARN, and Secrets Manager parameters."""

    target_data_provider_descriptors: Optional[list[DataProviderDescriptor]] = Field(
        default=UNSET, alias="TargetDataProviderDescriptors"
    )
    """Information about the target data provider, including the name or ARN, and Secrets Manager parameters."""

    instance_profile_arn: Optional[str] = Field(default=UNSET, alias="InstanceProfileArn")
    """The Amazon Resource Name (ARN) of the instance profile for your migration project."""

    instance_profile_name: Optional[str] = Field(default=UNSET, alias="InstanceProfileName")
    """The name of the associated instance profile."""

    transformation_rules: Optional[str] = Field(default=UNSET, alias="TransformationRules")
    """The transformation rules for the migration project in JSON format. Transformation rules let you customize how DMS
    Schema Conversion converts your source database objects, including renaming, adding prefixes or suffixes, and
    changing data types. For the transformation rule format and examples, see Transformation rules in DMS Schema
    Conversion. Homogeneous data migrations do not support transformation rules."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A user-friendly description of the migration project."""

    schema_conversion_application_attributes: Optional[ScApplicationAttributes] = Field(
        default=UNSET, alias="SchemaConversionApplicationAttributes"
    )


class MigrationProjectDict(TypedDict):
    migration_project_name: NotRequired[str]
    migration_project_arn: NotRequired[str]
    migration_project_creation_time: NotRequired[RFC3339DateTime]
    source_data_provider_descriptors: NotRequired[list[DataProviderDescriptorDict]]
    target_data_provider_descriptors: NotRequired[list[DataProviderDescriptorDict]]
    instance_profile_arn: NotRequired[str]
    instance_profile_name: NotRequired[str]
    transformation_rules: NotRequired[str]
    description: NotRequired[str]
    schema_conversion_application_attributes: NotRequired[ScApplicationAttributesDict]
