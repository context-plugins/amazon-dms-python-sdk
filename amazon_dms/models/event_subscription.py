from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EventSubscription(SdkBaseModel):
    customer_aws_id: Optional[str] = Field(default=UNSET, alias="CustomerAwsId")
    """The Amazon Web Services customer account associated with the DMS event notification subscription."""

    cust_subscription_id: Optional[str] = Field(default=UNSET, alias="CustSubscriptionId")
    """The DMS event notification subscription Id."""

    sns_topic_arn: Optional[str] = Field(default=UNSET, alias="SnsTopicArn")
    """The topic ARN of the DMS event notification subscription."""

    status: Optional[str] = Field(default=UNSET, alias="Status")
    """The status of the DMS event notification subscription. Constraints: Can be one of the following: creating |
    modifying | deleting | active | no-permission | topic-not-exist The status "no-permission" indicates that DMS no
    longer has permission to post to the SNS topic. The status "topic-not-exist" indicates that the topic was deleted
    after the subscription was created."""

    subscription_creation_time: Optional[str] = Field(default=UNSET, alias="SubscriptionCreationTime")
    """The time the DMS event notification subscription was created."""

    source_type: Optional[str] = Field(default=UNSET, alias="SourceType")
    """The type of DMS resource that generates events. Valid values: replication-instance | replication-server |
    security-group | replication-task"""

    source_ids_list: Optional[list[str]] = Field(default=UNSET, alias="SourceIdsList")
    """A list of source Ids for the event subscription."""

    event_categories_list: Optional[list[str]] = Field(default=UNSET, alias="EventCategoriesList")
    """A lists of event categories."""

    enabled: Optional[bool] = Field(default=UNSET, alias="Enabled")
    """Boolean value that indicates if the event subscription is enabled."""


class EventSubscriptionDict(TypedDict):
    customer_aws_id: NotRequired[str]
    cust_subscription_id: NotRequired[str]
    sns_topic_arn: NotRequired[str]
    status: NotRequired[str]
    subscription_creation_time: NotRequired[str]
    source_type: NotRequired[str]
    source_ids_list: NotRequired[list[str]]
    event_categories_list: NotRequired[list[str]]
    enabled: NotRequired[bool]
