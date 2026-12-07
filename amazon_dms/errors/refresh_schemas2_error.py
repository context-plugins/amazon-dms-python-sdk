from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

RefreshSchemas2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _RefreshSchemas2Error:
    def map(self, status_code: int, content: bytes) -> RefreshSchemas2ErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


refresh_schemas2_error_mapper: Final[ErrorMapper[RefreshSchemas2ErrorBody]] = _RefreshSchemas2Error()
