from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeMetadataModelExportsAsScriptErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeMetadataModelExportsAsScriptError:
    def map(self, status_code: int, content: bytes) -> DescribeMetadataModelExportsAsScriptErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_metadata_model_exports_as_script_error_mapper: Final[
    ErrorMapper[DescribeMetadataModelExportsAsScriptErrorBody]
] = _DescribeMetadataModelExportsAsScriptError()
