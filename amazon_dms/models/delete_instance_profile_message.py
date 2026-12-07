from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteInstanceProfileMessage(SdkBaseModel):
    instance_profile_identifier: str = Field(alias="InstanceProfileIdentifier")
    """The identifier of the instance profile to delete."""


class DeleteInstanceProfileMessageDict(TypedDict):
    instance_profile_identifier: str
