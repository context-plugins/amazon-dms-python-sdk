from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteDataProviderErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteDataProviderError:
    def map(self, status_code: int, content: bytes) -> DeleteDataProviderErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_data_provider_error_mapper: Final[ErrorMapper[DeleteDataProviderErrorBody]] = _DeleteDataProviderError()
