from __future__ import annotations

import os
from collections.abc import Awaitable, Callable, Sequence
from functools import cached_property
from types import TracebackType

from typing_extensions import Self

from .apis.aws_database_migration_service import AsyncAwsDatabaseMigrationService
from .apis.data_migration_api import AsyncDataMigrationApi
from .apis.data_provider_api import AsyncDataProviderApi
from .apis.endpoints import AsyncEndpoints
from .apis.instance_profile_api import AsyncInstanceProfileApi
from .apis.metadata_model_assessment import AsyncMetadataModelAssessment
from .apis.metadata_model_conversion import AsyncMetadataModelConversion
from .apis.metadata_model_creation import AsyncMetadataModelCreation
from .apis.migration_project_api import AsyncMigrationProjectApi
from .apis.operations import AsyncOperations
from .apis.replication_api import AsyncReplicationApi
from .apis.replication_config_api import AsyncReplicationConfigApi
from .apis.replication_instances import AsyncReplicationInstances
from .apis.replication_tasks import AsyncReplicationTasks
from .auth import AsyncAuthSchemes
from .base_client import DEFAULT_TIMEOUT, BaseAmazonDmsClient
from .core import (
    OPERATING_SYSTEM,
    PYTHON_RUNTIME,
    AsyncApiKeyHeaderScheme,
    AsyncHttpClient,
    AsyncHttpx2Client,
    AsyncRawClient,
    AsyncSdkHook,
    AsyncSdkHooksDict,
    LoggingOptionsOrDict,
    RetryOptionsOrDict,
    UnconfiguredAuthScheme,
    param,
)


class AsyncAmazonDmsClient(BaseAmazonDmsClient[AsyncRawClient]):
    def __init__(
        self,
        *,
        base_url: str | None = None,
        timeout: float = DEFAULT_TIMEOUT,
        retry_options: int | RetryOptionsOrDict | None = None,
        logging_options: LoggingOptionsOrDict | None = None,
        hooks: Sequence[AsyncSdkHook] | AsyncSdkHooksDict | None = None,
        custom_async_http_client: AsyncHttpClient | None = None,
        sigv4: str | Callable[[], Awaitable[str]] | None = None,
    ) -> None:
        super().__init__(
            base_url=base_url, timeout=timeout, retry_options=retry_options, logging_options=logging_options
        )
        self._raw_client = AsyncRawClient(
            http_client=(
                custom_async_http_client if custom_async_http_client is not None else AsyncHttpx2Client(timeout=timeout)
            ),
            retry_options=self._retry_options,
            logging_options=self._logging_options,
            hooks=hooks if hooks is not None else [],
            global_headers=[
                param[str]("User-Agent", "AmazonDmsClient/0.1.0 Python"),
                param[str]("X-APIMatic-Lang", "Python"),
                param[str]("X-APIMatic-Package-Version", "0.1.0"),
                param[str]("X-APIMatic-Gen-Version", "4.0.0"),
                param[str]("X-APIMatic-OS", OPERATING_SYSTEM),
                param[str]("X-APIMatic-Runtime", PYTHON_RUNTIME),
            ],
        )
        if sigv4 is None:
            sigv4 = os.environ.get("AMAZON_DMS_SIGV4", "").strip() or None
        self._auth = AsyncAuthSchemes(
            sigv4=(
                AsyncApiKeyHeaderScheme("Authorization", sigv4)
                if sigv4 is not None
                else UnconfiguredAuthScheme("sigv4")
            ),
        )

    @cached_property
    def aws_database_migration_service(self) -> AsyncAwsDatabaseMigrationService:
        return AsyncAwsDatabaseMigrationService(self._raw_client, self._server, self._auth)

    @cached_property
    def data_migration_api(self) -> AsyncDataMigrationApi:
        return AsyncDataMigrationApi(self._raw_client, self._server, self._auth)

    @cached_property
    def data_provider_api(self) -> AsyncDataProviderApi:
        return AsyncDataProviderApi(self._raw_client, self._server, self._auth)

    @cached_property
    def endpoints(self) -> AsyncEndpoints:
        return AsyncEndpoints(self._raw_client, self._server, self._auth)

    @cached_property
    def instance_profile_api(self) -> AsyncInstanceProfileApi:
        return AsyncInstanceProfileApi(self._raw_client, self._server, self._auth)

    @cached_property
    def metadata_model_assessment(self) -> AsyncMetadataModelAssessment:
        return AsyncMetadataModelAssessment(self._raw_client, self._server, self._auth)

    @cached_property
    def metadata_model_conversion(self) -> AsyncMetadataModelConversion:
        return AsyncMetadataModelConversion(self._raw_client, self._server, self._auth)

    @cached_property
    def metadata_model_creation(self) -> AsyncMetadataModelCreation:
        return AsyncMetadataModelCreation(self._raw_client, self._server, self._auth)

    @cached_property
    def migration_project_api(self) -> AsyncMigrationProjectApi:
        return AsyncMigrationProjectApi(self._raw_client, self._server, self._auth)

    @cached_property
    def operations(self) -> AsyncOperations:
        return AsyncOperations(self._raw_client, self._server, self._auth)

    @cached_property
    def replication_api(self) -> AsyncReplicationApi:
        return AsyncReplicationApi(self._raw_client, self._server, self._auth)

    @cached_property
    def replication_config_api(self) -> AsyncReplicationConfigApi:
        return AsyncReplicationConfigApi(self._raw_client, self._server, self._auth)

    @cached_property
    def replication_instances(self) -> AsyncReplicationInstances:
        return AsyncReplicationInstances(self._raw_client, self._server, self._auth)

    @cached_property
    def replication_tasks(self) -> AsyncReplicationTasks:
        return AsyncReplicationTasks(self._raw_client, self._server, self._auth)

    async def aclose(self) -> None:
        await self._raw_client.http_client.aclose()

    async def __aenter__(self) -> Self:
        return self

    async def __aexit__(
        self, exc_type: type[BaseException] | None, exc: BaseException | None, exc_tb: TracebackType | None
    ) -> None:
        await self.aclose()


AsyncClient = AsyncAmazonDmsClient
