from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_model import TagModel, TagModelDict


class CreateEventSubscriptionMessage(SdkBaseModel):
    subscription_name: str = Field(alias="SubscriptionName")
    """The name of the DMS event notification subscription. This name must be less than 255 characters."""

    sns_topic_arn: str = Field(alias="SnsTopicArn")
    """The Amazon Resource Name (ARN) of the Amazon SNS topic created for event notification. The ARN is created by
    Amazon SNS when you create a topic and subscribe to it."""

    source_type: Optional[str] = Field(default=UNSET, alias="SourceType")
    """The type of DMS resource that generates the events. For example, if you want to be notified of events generated
    by a replication instance, you set this parameter to replication-instance. If this value isn't specified, all events
    are returned. Valid values: replication-instance | replication-task"""

    event_categories: Optional[list[str]] = Field(default=UNSET, alias="EventCategories")
    """A list of event categories for a source type that you want to subscribe to. For more information, see Working
    with Events and Notifications in the Database Migration Service User Guide."""

    source_ids: Optional[list[str]] = Field(default=UNSET, alias="SourceIds")
    """A list of identifiers for which DMS provides notification events. If you don't specify a value, notifications are
    provided for all sources. If you specify multiple values, they must be of the same type. For example, if you specify
    a database instance ID, then all of the other values must be database instance IDs."""

    enabled: Optional[bool] = Field(default=UNSET, alias="Enabled")
    """A Boolean value; set to true to activate the subscription, or set to false to create the subscription but not
    activate it."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """One or more tags to be assigned to the event subscription."""


class CreateEventSubscriptionMessageDict(TypedDict):
    subscription_name: str
    sns_topic_arn: str
    source_type: NotRequired[str]
    event_categories: NotRequired[list[str]]
    source_ids: NotRequired[list[str]]
    enabled: NotRequired[bool]
    tags: NotRequired[list[TagModelDict]]
