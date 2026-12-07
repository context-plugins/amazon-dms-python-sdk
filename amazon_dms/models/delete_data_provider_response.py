from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_provider import DataProvider, DataProviderDict


class DeleteDataProviderResponse(SdkBaseModel):
    data_provider: Optional[DataProvider] = Field(default=UNSET, alias="DataProvider")


class DeleteDataProviderResponseDict(TypedDict):
    data_provider: NotRequired[DataProviderDict]
