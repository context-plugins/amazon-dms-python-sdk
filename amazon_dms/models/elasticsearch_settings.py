from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ElasticsearchSettings(SdkBaseModel):
    service_access_role_arn: str = Field(alias="ServiceAccessRoleArn")
    """The Amazon Resource Name (ARN) used by the service to access the IAM role. The role must allow the iam:PassRole
    action."""

    endpoint_uri: str = Field(alias="EndpointUri")
    """The endpoint for the OpenSearch cluster. DMS uses HTTPS if a transport protocol (http/https) is not specified."""

    full_load_error_percentage: Optional[int] = Field(default=UNSET, alias="FullLoadErrorPercentage")
    """The maximum percentage of records that can fail to be written before a full load operation stops. To avoid early
    failure, this counter is only effective after 1000 records are transferred. OpenSearch also has the concept of error
    monitoring during the last 10 minutes of an Observation Window. If transfer of all records fail in the last 10
    minutes, the full load operation stops."""

    error_retry_duration: Optional[int] = Field(default=UNSET, alias="ErrorRetryDuration")
    """The maximum number of seconds for which DMS retries failed API requests to the OpenSearch cluster."""

    use_new_mapping_type: Optional[bool] = Field(default=UNSET, alias="UseNewMappingType")
    """Set this option to true for DMS to migrate documentation using the documentation type _doc. OpenSearch and an
    Elasticsearch cluster only support the _doc documentation type in versions 7. x and later. The default value is
    false."""


class ElasticsearchSettingsDict(TypedDict):
    service_access_role_arn: str
    endpoint_uri: str
    full_load_error_percentage: NotRequired[int]
    error_retry_duration: NotRequired[int]
    use_new_mapping_type: NotRequired[bool]
