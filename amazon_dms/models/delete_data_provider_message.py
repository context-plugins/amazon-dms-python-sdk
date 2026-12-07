from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteDataProviderMessage(SdkBaseModel):
    data_provider_identifier: str = Field(alias="DataProviderIdentifier")
    """The identifier of the data provider to delete."""


class DeleteDataProviderMessageDict(TypedDict):
    data_provider_identifier: str
