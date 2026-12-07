from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_provider_descriptor_definition import DataProviderDescriptorDefinition, DataProviderDescriptorDefinitionDict
from .sc_application_attributes import ScApplicationAttributes, ScApplicationAttributesDict


class ModifyMigrationProjectMessage(SdkBaseModel):
    migration_project_identifier: str = Field(alias="MigrationProjectIdentifier")
    """The identifier of the migration project. Identifiers must begin with a letter and must contain only ASCII
    letters, digits, and hyphens. They can't end with a hyphen, or contain two consecutive hyphens."""

    migration_project_name: Optional[str] = Field(default=UNSET, alias="MigrationProjectName")
    """A user-friendly name for the migration project."""

    source_data_provider_descriptors: Optional[list[DataProviderDescriptorDefinition]] = Field(
        default=UNSET, alias="SourceDataProviderDescriptors"
    )
    """Information about the source data provider, including the name, ARN, and Amazon Web Services Secrets Manager
    parameters."""

    target_data_provider_descriptors: Optional[list[DataProviderDescriptorDefinition]] = Field(
        default=UNSET, alias="TargetDataProviderDescriptors"
    )
    """Information about the target data provider, including the name, ARN, and Amazon Web Services Secrets Manager
    parameters."""

    instance_profile_identifier: Optional[str] = Field(default=UNSET, alias="InstanceProfileIdentifier")
    """The name or Amazon Resource Name (ARN) for the instance profile."""

    transformation_rules: Optional[str] = Field(default=UNSET, alias="TransformationRules")
    """A JSON string that specifies the transformation rules for the migration project. Transformation rules let you
    customize how DMS Schema Conversion converts your source database objects, including renaming, adding prefixes or
    suffixes, and changing data types. For the transformation rule format and examples, see Transformation rules in DMS
    Schema Conversion. Homogeneous data migrations do not support transformation rules."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A user-friendly description of the migration project."""

    schema_conversion_application_attributes: Optional[ScApplicationAttributes] = Field(
        default=UNSET, alias="SchemaConversionApplicationAttributes"
    )


class ModifyMigrationProjectMessageDict(TypedDict):
    migration_project_identifier: str
    migration_project_name: NotRequired[str]
    source_data_provider_descriptors: NotRequired[list[DataProviderDescriptorDefinitionDict]]
    target_data_provider_descriptors: NotRequired[list[DataProviderDescriptorDefinitionDict]]
    instance_profile_identifier: NotRequired[str]
    transformation_rules: NotRequired[str]
    description: NotRequired[str]
    schema_conversion_application_attributes: NotRequired[ScApplicationAttributesDict]
