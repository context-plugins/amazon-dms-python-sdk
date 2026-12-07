from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ModifyEventSubscriptionMessage(SdkBaseModel):
    subscription_name: str = Field(alias="SubscriptionName")
    """The name of the DMS event notification subscription to be modified."""

    sns_topic_arn: Optional[str] = Field(default=UNSET, alias="SnsTopicArn")
    """The Amazon Resource Name (ARN) of the Amazon SNS topic created for event notification. The ARN is created by
    Amazon SNS when you create a topic and subscribe to it."""

    source_type: Optional[str] = Field(default=UNSET, alias="SourceType")
    """The type of DMS resource that generates the events you want to subscribe to. Valid values: replication-instance |
    replication-task"""

    event_categories: Optional[list[str]] = Field(default=UNSET, alias="EventCategories")
    """A list of event categories for a source type that you want to subscribe to. Use the DescribeEventCategories
    action to see a list of event categories."""

    enabled: Optional[bool] = Field(default=UNSET, alias="Enabled")
    """A Boolean value; set to true to activate the subscription."""


class ModifyEventSubscriptionMessageDict(TypedDict):
    subscription_name: str
    sns_topic_arn: NotRequired[str]
    source_type: NotRequired[str]
    event_categories: NotRequired[list[str]]
    enabled: NotRequired[bool]
