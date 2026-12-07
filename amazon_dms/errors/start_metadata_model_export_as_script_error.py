from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

StartMetadataModelExportAsScriptErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _StartMetadataModelExportAsScriptError:
    def map(self, status_code: int, content: bytes) -> StartMetadataModelExportAsScriptErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


start_metadata_model_export_as_script_error_mapper: Final[
    ErrorMapper[StartMetadataModelExportAsScriptErrorBody]
] = _StartMetadataModelExportAsScriptError()
