from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_model import TagModel, TagModelDict


class StartReplicationTaskAssessmentRunMessage(SdkBaseModel):
    replication_task_arn: str = Field(alias="ReplicationTaskArn")
    """Amazon Resource Name (ARN) of the migration task associated with the premigration assessment run that you want to
    start."""

    service_access_role_arn: str = Field(alias="ServiceAccessRoleArn")
    """ARN of the service role needed to start the assessment run. The role must allow the iam:PassRole action."""

    result_location_bucket: str = Field(alias="ResultLocationBucket")
    """Amazon S3 bucket where you want DMS to store the results of this assessment run."""

    result_location_folder: Optional[str] = Field(default=UNSET, alias="ResultLocationFolder")
    """Folder within an Amazon S3 bucket where you want DMS to store the results of this assessment run."""

    result_encryption_mode: Optional[str] = Field(default=UNSET, alias="ResultEncryptionMode")
    """Encryption mode that you can specify to encrypt the results of this assessment run. If you don't specify this
    request parameter, DMS stores the assessment run results without encryption. You can specify one of the options
    following: "SSE_S3" – The server-side encryption provided as a default by Amazon S3. "SSE_KMS" – Key Management
    Service (KMS) encryption. This encryption can use either a custom KMS encryption key that you specify or the default
    KMS encryption key that DMS provides."""

    result_kms_key_arn: Optional[str] = Field(default=UNSET, alias="ResultKmsKeyArn")
    """ARN of a custom KMS encryption key that you specify when you set ResultEncryptionMode to "SSE_KMS"."""

    assessment_run_name: str = Field(alias="AssessmentRunName")
    """Unique name to identify the assessment run."""

    include_only: Optional[list[str]] = Field(default=UNSET, alias="IncludeOnly")
    """Space-separated list of names for specific individual assessments that you want to include. These names come from
    the default list of individual assessments that DMS supports for the associated migration task. This task is
    specified by ReplicationTaskArn. You can't set a value for IncludeOnly if you also set a value for Exclude in the
    API operation. To identify the names of the default individual assessments that DMS supports for the associated
    migration task, run the DescribeApplicableIndividualAssessments operation using its own ReplicationTaskArn request
    parameter."""

    exclude: Optional[list[str]] = Field(default=UNSET, alias="Exclude")
    """Space-separated list of names for specific individual assessments that you want to exclude. These names come from
    the default list of individual assessments that DMS supports for the associated migration task. This task is
    specified by ReplicationTaskArn. You can't set a value for Exclude if you also set a value for IncludeOnly in the
    API operation. To identify the names of the default individual assessments that DMS supports for the associated
    migration task, run the DescribeApplicableIndividualAssessments operation using its own ReplicationTaskArn request
    parameter."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """One or more tags to be assigned to the premigration assessment run that you want to start."""


class StartReplicationTaskAssessmentRunMessageDict(TypedDict):
    replication_task_arn: str
    service_access_role_arn: str
    result_location_bucket: str
    result_location_folder: NotRequired[str]
    result_encryption_mode: NotRequired[str]
    result_kms_key_arn: NotRequired[str]
    assessment_run_name: str
    include_only: NotRequired[list[str]]
    exclude: NotRequired[list[str]]
    tags: NotRequired[list[TagModelDict]]
