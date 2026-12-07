from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InventoryData(SdkBaseModel):
    number_of_databases: Optional[int] = Field(default=UNSET, alias="NumberOfDatabases")
    """The number of databases in the Fleet Advisor collector inventory."""

    number_of_schemas: Optional[int] = Field(default=UNSET, alias="NumberOfSchemas")
    """The number of schemas in the Fleet Advisor collector inventory."""


class InventoryDataDict(TypedDict):
    number_of_databases: NotRequired[int]
    number_of_schemas: NotRequired[int]
