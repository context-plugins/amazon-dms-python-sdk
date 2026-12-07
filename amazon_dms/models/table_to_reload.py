from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class TableToReload(SdkBaseModel):
    schema_name: str = Field(alias="SchemaName")
    """The schema name of the table to be reloaded."""

    table_name: str = Field(alias="TableName")
    """The table name of the table to be reloaded."""


class TableToReloadDict(TypedDict):
    schema_name: str
    table_name: str
