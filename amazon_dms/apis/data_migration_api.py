from __future__ import annotations

from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_empty_response,
    empty_response,
    param,
    unwrap,
)
from ..errors.create_data_migration_error import CreateDataMigrationErrorBody, create_data_migration_error_mapper
from ..errors.delete_data_migration_error import DeleteDataMigrationErrorBody, delete_data_migration_error_mapper
from ..errors.describe_data_migrations_error import (
    DescribeDataMigrationsErrorBody,
    describe_data_migrations_error_mapper,
)
from ..errors.modify_data_migration_error import ModifyDataMigrationErrorBody, modify_data_migration_error_mapper
from ..errors.start_data_migration_error import StartDataMigrationErrorBody, start_data_migration_error_mapper
from ..errors.stop_data_migration_error import StopDataMigrationErrorBody, stop_data_migration_error_mapper
from ..models.enums.x_amz_target_aws_database_migration_service_data_migration_api import (
    XAmzTargetAwsDatabaseMigrationServiceDataMigrationApiOrStr,
)
from ..models.enums.x_amz_target_delete_data_migration import XAmzTargetDeleteDataMigrationOrStr
from ..models.enums.x_amz_target_describe_data_migrations import XAmzTargetDescribeDataMigrationsOrStr
from ..models.enums.x_amz_target_modify_data_migration import XAmzTargetModifyDataMigrationOrStr
from ..models.enums.x_amz_target_start_data_migration import XAmzTargetStartDataMigrationOrStr
from ..models.enums.x_amz_target_stop_data_migration import XAmzTargetStopDataMigrationOrStr
from ..server.server import Server


class DataMigrationApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = DataMigrationApiWithRawResponse(client, server, auth)

    def create_data_migration(
        self,
        x_amz_target: XAmzTargetAwsDatabaseMigrationServiceDataMigrationApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a data migration using the provided settings.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: FailedDependencyFault; InvalidOperationFault; ResourceAlreadyExistsFault; ResourceNotFoundFault;
                ResourceQuotaExceededFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_data_migration(x_amz_target, request_options=request_options))

    def delete_data_migration(
        self, x_amz_target: XAmzTargetDeleteDataMigrationOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes the specified data migration.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: FailedDependencyFault; InvalidResourceStateFault; ResourceNotFoundFault ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.delete_data_migration(x_amz_target, request_options=request_options))

    def describe_data_migrations(
        self,
        x_amz_target: XAmzTargetDescribeDataMigrationsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns information about data migrations.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: FailedDependencyFault; InvalidResourceStateFault; ResourceNotFoundFault ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.describe_data_migrations(x_amz_target, request_options=request_options))

    def modify_data_migration(
        self, x_amz_target: XAmzTargetModifyDataMigrationOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Modifies an existing DMS data migration.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: FailedDependencyFault; InvalidResourceStateFault; ResourceNotFoundFault ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.modify_data_migration(x_amz_target, request_options=request_options))

    def start_data_migration(
        self, x_amz_target: XAmzTargetStartDataMigrationOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Starts the specified data migration.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: FailedDependencyFault; InvalidOperationFault; InvalidResourceStateFault; ResourceNotFoundFault;
                ResourceQuotaExceededFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.start_data_migration(x_amz_target, request_options=request_options))

    def stop_data_migration(
        self, x_amz_target: XAmzTargetStopDataMigrationOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Stops the specified data migration.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: FailedDependencyFault; InvalidResourceStateFault; ResourceNotFoundFault ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.stop_data_migration(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> DataMigrationApiWithRawResponse:
        return self._with_raw_response


class AsyncDataMigrationApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncDataMigrationApiWithRawResponse(client, server, auth)

    async def create_data_migration(
        self,
        x_amz_target: XAmzTargetAwsDatabaseMigrationServiceDataMigrationApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a data migration using the provided settings.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: FailedDependencyFault; InvalidOperationFault; ResourceAlreadyExistsFault; ResourceNotFoundFault;
                ResourceQuotaExceededFault ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.create_data_migration(x_amz_target, request_options=request_options)
        )

    async def delete_data_migration(
        self,
        x_amz_target: XAmzTargetDeleteDataMigrationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified data migration.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: FailedDependencyFault; InvalidResourceStateFault; ResourceNotFoundFault ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_data_migration(x_amz_target, request_options=request_options)
        )

    async def describe_data_migrations(
        self,
        x_amz_target: XAmzTargetDescribeDataMigrationsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns information about data migrations.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: FailedDependencyFault; InvalidResourceStateFault; ResourceNotFoundFault ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_data_migrations(x_amz_target, request_options=request_options)
        )

    async def modify_data_migration(
        self,
        x_amz_target: XAmzTargetModifyDataMigrationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies an existing DMS data migration.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: FailedDependencyFault; InvalidResourceStateFault; ResourceNotFoundFault ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.modify_data_migration(x_amz_target, request_options=request_options)
        )

    async def start_data_migration(
        self,
        x_amz_target: XAmzTargetStartDataMigrationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Starts the specified data migration.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: FailedDependencyFault; InvalidOperationFault; InvalidResourceStateFault; ResourceNotFoundFault;
                ResourceQuotaExceededFault ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.start_data_migration(x_amz_target, request_options=request_options))

    async def stop_data_migration(
        self,
        x_amz_target: XAmzTargetStopDataMigrationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Stops the specified data migration.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: FailedDependencyFault; InvalidResourceStateFault; ResourceNotFoundFault ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.stop_data_migration(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncDataMigrationApiWithRawResponse:
        return self._with_raw_response


class DataMigrationApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_data_migration(
        self,
        x_amz_target: XAmzTargetAwsDatabaseMigrationServiceDataMigrationApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateDataMigrationErrorBody]:
        """Creates a data migration using the provided settings.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateDataMigration"),
            headers=[
                param[XAmzTargetAwsDatabaseMigrationServiceDataMigrationApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_data_migration_error_mapper,
            request_options=request_options,
        )

    def delete_data_migration(
        self, x_amz_target: XAmzTargetDeleteDataMigrationOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteDataMigrationErrorBody]:
        """Deletes the specified data migration.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteDataMigration"),
            headers=[
                param[XAmzTargetDeleteDataMigrationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_data_migration_error_mapper,
            request_options=request_options,
        )

    def describe_data_migrations(
        self,
        x_amz_target: XAmzTargetDescribeDataMigrationsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeDataMigrationsErrorBody]:
        """Returns information about data migrations.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeDataMigrations"),
            headers=[
                param[XAmzTargetDescribeDataMigrationsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_data_migrations_error_mapper,
            request_options=request_options,
        )

    def modify_data_migration(
        self, x_amz_target: XAmzTargetModifyDataMigrationOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ModifyDataMigrationErrorBody]:
        """Modifies an existing DMS data migration.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ModifyDataMigration"),
            headers=[
                param[XAmzTargetModifyDataMigrationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=modify_data_migration_error_mapper,
            request_options=request_options,
        )

    def start_data_migration(
        self, x_amz_target: XAmzTargetStartDataMigrationOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, StartDataMigrationErrorBody]:
        """Starts the specified data migration.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#StartDataMigration"),
            headers=[
                param[XAmzTargetStartDataMigrationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=start_data_migration_error_mapper,
            request_options=request_options,
        )

    def stop_data_migration(
        self, x_amz_target: XAmzTargetStopDataMigrationOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, StopDataMigrationErrorBody]:
        """Stops the specified data migration.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#StopDataMigration"),
            headers=[
                param[XAmzTargetStopDataMigrationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=stop_data_migration_error_mapper,
            request_options=request_options,
        )


class AsyncDataMigrationApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_data_migration(
        self,
        x_amz_target: XAmzTargetAwsDatabaseMigrationServiceDataMigrationApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateDataMigrationErrorBody]:
        """Creates a data migration using the provided settings.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateDataMigration"),
            headers=[
                param[XAmzTargetAwsDatabaseMigrationServiceDataMigrationApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_data_migration_error_mapper,
            request_options=request_options,
        )

    async def delete_data_migration(
        self,
        x_amz_target: XAmzTargetDeleteDataMigrationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteDataMigrationErrorBody]:
        """Deletes the specified data migration.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteDataMigration"),
            headers=[
                param[XAmzTargetDeleteDataMigrationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_data_migration_error_mapper,
            request_options=request_options,
        )

    async def describe_data_migrations(
        self,
        x_amz_target: XAmzTargetDescribeDataMigrationsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeDataMigrationsErrorBody]:
        """Returns information about data migrations.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeDataMigrations"),
            headers=[
                param[XAmzTargetDescribeDataMigrationsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_data_migrations_error_mapper,
            request_options=request_options,
        )

    async def modify_data_migration(
        self,
        x_amz_target: XAmzTargetModifyDataMigrationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ModifyDataMigrationErrorBody]:
        """Modifies an existing DMS data migration.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ModifyDataMigration"),
            headers=[
                param[XAmzTargetModifyDataMigrationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=modify_data_migration_error_mapper,
            request_options=request_options,
        )

    async def start_data_migration(
        self,
        x_amz_target: XAmzTargetStartDataMigrationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, StartDataMigrationErrorBody]:
        """Starts the specified data migration.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#StartDataMigration"),
            headers=[
                param[XAmzTargetStartDataMigrationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=start_data_migration_error_mapper,
            request_options=request_options,
        )

    async def stop_data_migration(
        self,
        x_amz_target: XAmzTargetStopDataMigrationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, StopDataMigrationErrorBody]:
        """Stops the specified data migration.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#StopDataMigration"),
            headers=[
                param[XAmzTargetStopDataMigrationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=stop_data_migration_error_mapper,
            request_options=request_options,
        )
