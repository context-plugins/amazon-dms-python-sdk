from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateFleetAdvisorCollectorResponse(SdkBaseModel):
    collector_referenced_id: Optional[str] = Field(default=UNSET, alias="CollectorReferencedId")
    """The unique ID of the new Fleet Advisor collector, for example: 22fda70c-40d5-4acf-b233-a495bd8eb7f5"""

    collector_name: Optional[str] = Field(default=UNSET, alias="CollectorName")
    """The name of the new Fleet Advisor collector."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A summary description of the Fleet Advisor collector."""

    service_access_role_arn: Optional[str] = Field(default=UNSET, alias="ServiceAccessRoleArn")
    """The IAM role that grants permissions to access the specified Amazon S3 bucket."""

    s3_bucket_name: Optional[str] = Field(default=UNSET, alias="S3BucketName")
    """The Amazon S3 bucket that the collector uses to store inventory metadata."""


class CreateFleetAdvisorCollectorResponseDict(TypedDict):
    collector_referenced_id: NotRequired[str]
    collector_name: NotRequired[str]
    description: NotRequired[str]
    service_access_role_arn: NotRequired[str]
    s3_bucket_name: NotRequired[str]
