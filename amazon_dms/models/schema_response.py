from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .database_short_info_response import DatabaseShortInfoResponse, DatabaseShortInfoResponseDict
from .schema_short_info_response import SchemaShortInfoResponse, SchemaShortInfoResponseDict
from .server_short_info_response import ServerShortInfoResponse, ServerShortInfoResponseDict


class SchemaResponse(SdkBaseModel):
    code_line_count: Optional[int] = Field(default=UNSET, alias="CodeLineCount")
    """The number of lines of code in a schema in a Fleet Advisor collector inventory."""

    code_size: Optional[int] = Field(default=UNSET, alias="CodeSize")
    """The size level of the code in a schema in a Fleet Advisor collector inventory."""

    complexity: Optional[str] = Field(default=UNSET, alias="Complexity")
    """The complexity level of the code in a schema in a Fleet Advisor collector inventory."""

    server: Optional[ServerShortInfoResponse] = Field(default=UNSET, alias="Server")
    database_instance: Optional[DatabaseShortInfoResponse] = Field(default=UNSET, alias="DatabaseInstance")
    schema_id: Optional[str] = Field(default=UNSET, alias="SchemaId")
    """The ID of a schema in a Fleet Advisor collector inventory."""

    schema_name: Optional[str] = Field(default=UNSET, alias="SchemaName")
    """The name of a schema in a Fleet Advisor collector inventory."""

    original_schema: Optional[SchemaShortInfoResponse] = Field(default=UNSET, alias="OriginalSchema")
    similarity: Optional[float] = Field(default=UNSET, alias="Similarity")
    """The similarity value for a schema in a Fleet Advisor collector inventory. A higher similarity value indicates
    that a schema is likely to be a duplicate."""


class SchemaResponseDict(TypedDict):
    code_line_count: NotRequired[int]
    code_size: NotRequired[int]
    complexity: NotRequired[str]
    server: NotRequired[ServerShortInfoResponseDict]
    database_instance: NotRequired[DatabaseShortInfoResponseDict]
    schema_id: NotRequired[str]
    schema_name: NotRequired[str]
    original_schema: NotRequired[SchemaShortInfoResponseDict]
    similarity: NotRequired[float]
