from __future__ import annotations

import os
from collections.abc import Callable, Sequence
from functools import cached_property
from types import TracebackType

from typing_extensions import Self

from .apis.aws_database_migration_service import AwsDatabaseMigrationService
from .apis.data_migration_api import DataMigrationApi
from .apis.data_provider_api import DataProviderApi
from .apis.endpoints import Endpoints
from .apis.instance_profile_api import InstanceProfileApi
from .apis.metadata_model_assessment import MetadataModelAssessment
from .apis.metadata_model_conversion import MetadataModelConversion
from .apis.metadata_model_creation import MetadataModelCreation
from .apis.migration_project_api import MigrationProjectApi
from .apis.operations import Operations
from .apis.replication_api import ReplicationApi
from .apis.replication_config_api import ReplicationConfigApi
from .apis.replication_instances import ReplicationInstances
from .apis.replication_tasks import ReplicationTasks
from .auth import AuthSchemes
from .base_client import DEFAULT_TIMEOUT, BaseAmazonDmsClient
from .core import (
    OPERATING_SYSTEM,
    PYTHON_RUNTIME,
    ApiKeyHeaderScheme,
    HttpClient,
    Httpx2Client,
    LoggingOptionsOrDict,
    RawClient,
    RetryOptionsOrDict,
    SdkHook,
    SdkHooksDict,
    UnconfiguredAuthScheme,
    param,
)


class AmazonDmsClient(BaseAmazonDmsClient[RawClient]):
    def __init__(
        self,
        *,
        base_url: str | None = None,
        timeout: float = DEFAULT_TIMEOUT,
        retry_options: int | RetryOptionsOrDict | None = None,
        logging_options: LoggingOptionsOrDict | None = None,
        hooks: Sequence[SdkHook] | SdkHooksDict | None = None,
        custom_http_client: HttpClient | None = None,
        sigv4: str | Callable[[], str] | None = None,
    ) -> None:
        super().__init__(
            base_url=base_url, timeout=timeout, retry_options=retry_options, logging_options=logging_options
        )
        self._raw_client = RawClient(
            http_client=custom_http_client if custom_http_client is not None else Httpx2Client(timeout=timeout),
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
        self._auth = AuthSchemes(
            sigv4=ApiKeyHeaderScheme("Authorization", sigv4) if sigv4 is not None else UnconfiguredAuthScheme("sigv4")
        )

    @cached_property
    def aws_database_migration_service(self) -> AwsDatabaseMigrationService:
        return AwsDatabaseMigrationService(self._raw_client, self._server, self._auth)

    @cached_property
    def data_migration_api(self) -> DataMigrationApi:
        return DataMigrationApi(self._raw_client, self._server, self._auth)

    @cached_property
    def data_provider_api(self) -> DataProviderApi:
        return DataProviderApi(self._raw_client, self._server, self._auth)

    @cached_property
    def endpoints(self) -> Endpoints:
        return Endpoints(self._raw_client, self._server, self._auth)

    @cached_property
    def instance_profile_api(self) -> InstanceProfileApi:
        return InstanceProfileApi(self._raw_client, self._server, self._auth)

    @cached_property
    def metadata_model_assessment(self) -> MetadataModelAssessment:
        return MetadataModelAssessment(self._raw_client, self._server, self._auth)

    @cached_property
    def metadata_model_conversion(self) -> MetadataModelConversion:
        return MetadataModelConversion(self._raw_client, self._server, self._auth)

    @cached_property
    def metadata_model_creation(self) -> MetadataModelCreation:
        return MetadataModelCreation(self._raw_client, self._server, self._auth)

    @cached_property
    def migration_project_api(self) -> MigrationProjectApi:
        return MigrationProjectApi(self._raw_client, self._server, self._auth)

    @cached_property
    def operations(self) -> Operations:
        return Operations(self._raw_client, self._server, self._auth)

    @cached_property
    def replication_api(self) -> ReplicationApi:
        return ReplicationApi(self._raw_client, self._server, self._auth)

    @cached_property
    def replication_config_api(self) -> ReplicationConfigApi:
        return ReplicationConfigApi(self._raw_client, self._server, self._auth)

    @cached_property
    def replication_instances(self) -> ReplicationInstances:
        return ReplicationInstances(self._raw_client, self._server, self._auth)

    @cached_property
    def replication_tasks(self) -> ReplicationTasks:
        return ReplicationTasks(self._raw_client, self._server, self._auth)

    def close(self) -> None:
        self._raw_client.http_client.close()

    def __enter__(self) -> Self:
        return self

    def __exit__(
        self, exc_type: type[BaseException] | None, exc: BaseException | None, exc_tb: TracebackType | None
    ) -> None:
        self.close()


Client = AmazonDmsClient
