from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateDataProviderErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateDataProviderError:
    def map(self, status_code: int, content: bytes) -> CreateDataProviderErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_data_provider_error_mapper: Final[ErrorMapper[CreateDataProviderErrorBody]] = _CreateDataProviderError()
