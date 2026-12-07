from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .metadata_model_reference import MetadataModelReference, MetadataModelReferenceDict


class DescribeMetadataModelResponse(SdkBaseModel):
    metadata_model_name: Optional[str] = Field(default=UNSET, alias="MetadataModelName")
    """The name of the metadata model."""

    metadata_model_type: Optional[str] = Field(default=UNSET, alias="MetadataModelType")
    """The type of the metadata model."""

    target_metadata_models: Optional[list[MetadataModelReference]] = Field(default=UNSET, alias="TargetMetadataModels")
    """A list of counterpart metadata models in the target. This field is populated only when Origin is SOURCE and after
    the object has been converted by DMS Schema Conversion."""

    definition: Optional[str] = Field(default=UNSET, alias="Definition")
    """The SQL text of the metadata model. This field might not be populated for some metadata models."""


class DescribeMetadataModelResponseDict(TypedDict):
    metadata_model_name: NotRequired[str]
    metadata_model_type: NotRequired[str]
    target_metadata_models: NotRequired[list[MetadataModelReferenceDict]]
    definition: NotRequired[str]
