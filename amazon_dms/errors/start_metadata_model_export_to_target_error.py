from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

StartMetadataModelExportToTargetErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _StartMetadataModelExportToTargetError:
    def map(self, status_code: int, content: bytes) -> StartMetadataModelExportToTargetErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


start_metadata_model_export_to_target_error_mapper: Final[
    ErrorMapper[StartMetadataModelExportToTargetErrorBody]
] = _StartMetadataModelExportToTargetError()
