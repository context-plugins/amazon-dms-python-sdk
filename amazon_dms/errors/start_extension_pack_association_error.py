from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

StartExtensionPackAssociationErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _StartExtensionPackAssociationError:
    def map(self, status_code: int, content: bytes) -> StartExtensionPackAssociationErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


start_extension_pack_association_error_mapper: Final[
    ErrorMapper[StartExtensionPackAssociationErrorBody]
] = _StartExtensionPackAssociationError()
