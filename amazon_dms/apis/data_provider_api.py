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
from ..errors.create_data_provider_error import CreateDataProviderErrorBody, create_data_provider_error_mapper
from ..errors.delete_data_provider_error import DeleteDataProviderErrorBody, delete_data_provider_error_mapper
from ..errors.describe_data_providers_error import DescribeDataProvidersErrorBody, describe_data_providers_error_mapper
from ..errors.modify_data_provider_error import ModifyDataProviderErrorBody, modify_data_provider_error_mapper
from ..models.enums.x_amz_target_aws_database_migration_service_data_provider_api import (
    XAmzTargetAwsDatabaseMigrationServiceDataProviderApiOrStr,
)
from ..models.enums.x_amz_target_delete_data_provider import XAmzTargetDeleteDataProviderOrStr
from ..models.enums.x_amz_target_describe_data_providers import XAmzTargetDescribeDataProvidersOrStr
from ..models.enums.x_amz_target_modify_data_provider import XAmzTargetModifyDataProviderOrStr
from ..server.server import Server


class DataProviderApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = DataProviderApiWithRawResponse(client, server, auth)

    def create_data_provider(
        self,
        x_amz_target: XAmzTargetAwsDatabaseMigrationServiceDataProviderApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a data provider using the provided settings. A data provider stores a data store type and location
        information about your database. Required permissions: dms:CreateDataProvider. For more information, see
        Actions, resources, and condition keys for Database Migration Service.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedFault; FailedDependencyFault; ResourceAlreadyExistsFault; ResourceQuotaExceededFault
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_data_provider(x_amz_target, request_options=request_options))

    def delete_data_provider(
        self, x_amz_target: XAmzTargetDeleteDataProviderOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes the specified data provider. Required permissions: dms:DeleteDataProvider. For more information, see
        Actions, resources, and condition keys for Database Migration Service. All migration projects associated with
        the data provider must be deleted or modified before you can delete the data provider.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedFault; FailedDependencyFault; InvalidResourceStateFault; ResourceNotFoundFault
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_data_provider(x_amz_target, request_options=request_options))

    def describe_data_providers(
        self, x_amz_target: XAmzTargetDescribeDataProvidersOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns a paginated list of data providers for your account in the current region. Required permissions:
        dms:ListDataProviders. For more information, see Actions, resources, and condition keys for Database Migration
        Service.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedFault; FailedDependencyFault; ResourceNotFoundFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_data_providers(x_amz_target, request_options=request_options))

    def modify_data_provider(
        self, x_amz_target: XAmzTargetModifyDataProviderOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Modifies the specified data provider using the provided settings. Required permissions:
        dms:UpdateDataProvider. For more information, see Actions, resources, and condition keys for Database Migration
        Service. You must remove the data provider from all migration projects before you can modify it.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedFault; FailedDependencyFault; InvalidResourceStateFault; ResourceNotFoundFault
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.modify_data_provider(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> DataProviderApiWithRawResponse:
        return self._with_raw_response


class AsyncDataProviderApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncDataProviderApiWithRawResponse(client, server, auth)

    async def create_data_provider(
        self,
        x_amz_target: XAmzTargetAwsDatabaseMigrationServiceDataProviderApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a data provider using the provided settings. A data provider stores a data store type and location
        information about your database. Required permissions: dms:CreateDataProvider. For more information, see
        Actions, resources, and condition keys for Database Migration Service.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedFault; FailedDependencyFault; ResourceAlreadyExistsFault; ResourceQuotaExceededFault
                ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_data_provider(x_amz_target, request_options=request_options))

    async def delete_data_provider(
        self,
        x_amz_target: XAmzTargetDeleteDataProviderOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified data provider. Required permissions: dms:DeleteDataProvider. For more information, see
        Actions, resources, and condition keys for Database Migration Service. All migration projects associated with
        the data provider must be deleted or modified before you can delete the data provider.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedFault; FailedDependencyFault; InvalidResourceStateFault; ResourceNotFoundFault
                ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_data_provider(x_amz_target, request_options=request_options))

    async def describe_data_providers(
        self,
        x_amz_target: XAmzTargetDescribeDataProvidersOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a paginated list of data providers for your account in the current region. Required permissions:
        dms:ListDataProviders. For more information, see Actions, resources, and condition keys for Database Migration
        Service.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedFault; FailedDependencyFault; ResourceNotFoundFault ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_data_providers(x_amz_target, request_options=request_options)
        )

    async def modify_data_provider(
        self,
        x_amz_target: XAmzTargetModifyDataProviderOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies the specified data provider using the provided settings. Required permissions:
        dms:UpdateDataProvider. For more information, see Actions, resources, and condition keys for Database Migration
        Service. You must remove the data provider from all migration projects before you can modify it.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedFault; FailedDependencyFault; InvalidResourceStateFault; ResourceNotFoundFault
                ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.modify_data_provider(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncDataProviderApiWithRawResponse:
        return self._with_raw_response


class DataProviderApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_data_provider(
        self,
        x_amz_target: XAmzTargetAwsDatabaseMigrationServiceDataProviderApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateDataProviderErrorBody]:
        """Creates a data provider using the provided settings. A data provider stores a data store type and location
        information about your database. Required permissions: dms:CreateDataProvider. For more information, see
        Actions, resources, and condition keys for Database Migration Service.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateDataProvider"),
            headers=[
                param[XAmzTargetAwsDatabaseMigrationServiceDataProviderApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_data_provider_error_mapper,
            request_options=request_options,
        )

    def delete_data_provider(
        self, x_amz_target: XAmzTargetDeleteDataProviderOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteDataProviderErrorBody]:
        """Deletes the specified data provider. Required permissions: dms:DeleteDataProvider. For more information, see
        Actions, resources, and condition keys for Database Migration Service. All migration projects associated with
        the data provider must be deleted or modified before you can delete the data provider.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteDataProvider"),
            headers=[
                param[XAmzTargetDeleteDataProviderOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_data_provider_error_mapper,
            request_options=request_options,
        )

    def describe_data_providers(
        self, x_amz_target: XAmzTargetDescribeDataProvidersOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeDataProvidersErrorBody]:
        """Returns a paginated list of data providers for your account in the current region. Required permissions:
        dms:ListDataProviders. For more information, see Actions, resources, and condition keys for Database Migration
        Service.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeDataProviders"),
            headers=[
                param[XAmzTargetDescribeDataProvidersOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_data_providers_error_mapper,
            request_options=request_options,
        )

    def modify_data_provider(
        self, x_amz_target: XAmzTargetModifyDataProviderOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ModifyDataProviderErrorBody]:
        """Modifies the specified data provider using the provided settings. Required permissions:
        dms:UpdateDataProvider. For more information, see Actions, resources, and condition keys for Database Migration
        Service. You must remove the data provider from all migration projects before you can modify it.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ModifyDataProvider"),
            headers=[
                param[XAmzTargetModifyDataProviderOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=modify_data_provider_error_mapper,
            request_options=request_options,
        )


class AsyncDataProviderApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_data_provider(
        self,
        x_amz_target: XAmzTargetAwsDatabaseMigrationServiceDataProviderApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateDataProviderErrorBody]:
        """Creates a data provider using the provided settings. A data provider stores a data store type and location
        information about your database. Required permissions: dms:CreateDataProvider. For more information, see
        Actions, resources, and condition keys for Database Migration Service.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateDataProvider"),
            headers=[
                param[XAmzTargetAwsDatabaseMigrationServiceDataProviderApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_data_provider_error_mapper,
            request_options=request_options,
        )

    async def delete_data_provider(
        self,
        x_amz_target: XAmzTargetDeleteDataProviderOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteDataProviderErrorBody]:
        """Deletes the specified data provider. Required permissions: dms:DeleteDataProvider. For more information, see
        Actions, resources, and condition keys for Database Migration Service. All migration projects associated with
        the data provider must be deleted or modified before you can delete the data provider.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteDataProvider"),
            headers=[
                param[XAmzTargetDeleteDataProviderOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_data_provider_error_mapper,
            request_options=request_options,
        )

    async def describe_data_providers(
        self,
        x_amz_target: XAmzTargetDescribeDataProvidersOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeDataProvidersErrorBody]:
        """Returns a paginated list of data providers for your account in the current region. Required permissions:
        dms:ListDataProviders. For more information, see Actions, resources, and condition keys for Database Migration
        Service.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeDataProviders"),
            headers=[
                param[XAmzTargetDescribeDataProvidersOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_data_providers_error_mapper,
            request_options=request_options,
        )

    async def modify_data_provider(
        self,
        x_amz_target: XAmzTargetModifyDataProviderOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ModifyDataProviderErrorBody]:
        """Modifies the specified data provider using the provided settings. Required permissions:
        dms:UpdateDataProvider. For more information, see Actions, resources, and condition keys for Database Migration
        Service. You must remove the data provider from all migration projects before you can modify it.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ModifyDataProvider"),
            headers=[
                param[XAmzTargetModifyDataProviderOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=modify_data_provider_error_mapper,
            request_options=request_options,
        )
