from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_provider_descriptor_definition import DataProviderDescriptorDefinition, DataProviderDescriptorDefinitionDict
from .sc_application_attributes import ScApplicationAttributes, ScApplicationAttributesDict
from .tag_model import TagModel, TagModelDict


class CreateMigrationProjectMessage(SdkBaseModel):
    migration_project_name: Optional[str] = Field(default=UNSET, alias="MigrationProjectName")
    """A user-friendly name for the migration project."""

    source_data_provider_descriptors: list[DataProviderDescriptorDefinition] = Field(
        alias="SourceDataProviderDescriptors"
    )
    """Information about the source data provider, including the name, ARN, and Secrets Manager parameters."""

    target_data_provider_descriptors: list[DataProviderDescriptorDefinition] = Field(
        alias="TargetDataProviderDescriptors"
    )
    """Information about the target data provider, including the name, ARN, and Amazon Web Services Secrets Manager
    parameters."""

    instance_profile_identifier: str = Field(alias="InstanceProfileIdentifier")
    """The identifier of the associated instance profile. Identifiers must begin with a letter and must contain only
    ASCII letters, digits, and hyphens. They can't end with a hyphen, or contain two consecutive hyphens."""

    transformation_rules: Optional[str] = Field(default=UNSET, alias="TransformationRules")
    """A JSON string that specifies the transformation rules for the migration project. Transformation rules let you
    customize how DMS Schema Conversion converts your source database objects, including renaming, adding prefixes or
    suffixes, and changing data types. For the transformation rule format and examples, see Transformation rules in DMS
    Schema Conversion. Homogeneous data migrations do not support transformation rules."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A user-friendly description of the migration project."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """One or more tags to be assigned to the migration project."""

    schema_conversion_application_attributes: Optional[ScApplicationAttributes] = Field(
        default=UNSET, alias="SchemaConversionApplicationAttributes"
    )


class CreateMigrationProjectMessageDict(TypedDict):
    migration_project_name: NotRequired[str]
    source_data_provider_descriptors: list[DataProviderDescriptorDefinitionDict]
    target_data_provider_descriptors: list[DataProviderDescriptorDefinitionDict]
    instance_profile_identifier: str
    transformation_rules: NotRequired[str]
    description: NotRequired[str]
    tags: NotRequired[list[TagModelDict]]
    schema_conversion_application_attributes: NotRequired[ScApplicationAttributesDict]
