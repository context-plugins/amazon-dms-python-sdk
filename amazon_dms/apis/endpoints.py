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
from ..errors.create_endpoint2_error import CreateEndpoint2ErrorBody, create_endpoint2_error_mapper
from ..errors.delete_endpoint2_error import DeleteEndpoint2ErrorBody, delete_endpoint2_error_mapper
from ..errors.describe_endpoints2_error import DescribeEndpoints2ErrorBody, describe_endpoints2_error_mapper
from ..errors.modify_endpoint2_error import ModifyEndpoint2ErrorBody, modify_endpoint2_error_mapper
from ..models.enums.x_amz_target_create_endpoint import XAmzTargetCreateEndpointOrStr
from ..models.enums.x_amz_target_delete_endpoint import XAmzTargetDeleteEndpointOrStr
from ..models.enums.x_amz_target_describe_endpoints import XAmzTargetDescribeEndpointsOrStr
from ..models.enums.x_amz_target_modify_endpoint import XAmzTargetModifyEndpointOrStr
from ..server.server import Server


class Endpoints:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = EndpointsWithRawResponse(client, server, auth)

    def create_endpoint2(
        self, x_amz_target: XAmzTargetCreateEndpointOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Creates an endpoint using the provided settings. For a MySQL source or target endpoint, don't explicitly
        specify the database using the DatabaseName request parameter on the CreateEndpoint API call. Specifying
        DatabaseName when you create a MySQL endpoint replicates all the task tables to this single database. For MySQL
        endpoints, you specify the database only when you specify the schema in the table-mapping rules of the DMS task.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedFault; InvalidResourceStateFault; KMSKeyNotAccessibleFault;
                ResourceAlreadyExistsFault; ResourceNotFoundFault; ResourceQuotaExceededFault; S3AccessDeniedFault
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_endpoint2(x_amz_target, request_options=request_options))

    def delete_endpoint2(
        self, x_amz_target: XAmzTargetDeleteEndpointOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes the specified endpoint. All tasks associated with the endpoint must be deleted before you can delete
        the endpoint.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidResourceStateFault; ResourceNotFoundFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_endpoint2(x_amz_target, request_options=request_options))

    def describe_endpoints2(
        self, x_amz_target: XAmzTargetDescribeEndpointsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns information about the endpoints for your account in the current region.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_endpoints2(x_amz_target, request_options=request_options))

    def modify_endpoint2(
        self, x_amz_target: XAmzTargetModifyEndpointOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Modifies the specified endpoint. For a MySQL source or target endpoint, don't explicitly specify the database
        using the DatabaseName request parameter on the ModifyEndpoint API call. Specifying DatabaseName when you modify
        a MySQL endpoint replicates all the task tables to this single database. For MySQL endpoints, you specify the
        database only when you specify the schema in the table-mapping rules of the DMS task.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedFault; InvalidResourceStateFault; KMSKeyNotAccessibleFault;
                ResourceAlreadyExistsFault; ResourceNotFoundFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.modify_endpoint2(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> EndpointsWithRawResponse:
        return self._with_raw_response


class AsyncEndpoints:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncEndpointsWithRawResponse(client, server, auth)

    async def create_endpoint2(
        self, x_amz_target: XAmzTargetCreateEndpointOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Creates an endpoint using the provided settings. For a MySQL source or target endpoint, don't explicitly
        specify the database using the DatabaseName request parameter on the CreateEndpoint API call. Specifying
        DatabaseName when you create a MySQL endpoint replicates all the task tables to this single database. For MySQL
        endpoints, you specify the database only when you specify the schema in the table-mapping rules of the DMS task.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedFault; InvalidResourceStateFault; KMSKeyNotAccessibleFault;
                ResourceAlreadyExistsFault; ResourceNotFoundFault; ResourceQuotaExceededFault; S3AccessDeniedFault
                ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_endpoint2(x_amz_target, request_options=request_options))

    async def delete_endpoint2(
        self, x_amz_target: XAmzTargetDeleteEndpointOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Deletes the specified endpoint. All tasks associated with the endpoint must be deleted before you can delete
        the endpoint.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidResourceStateFault; ResourceNotFoundFault ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_endpoint2(x_amz_target, request_options=request_options))

    async def describe_endpoints2(
        self,
        x_amz_target: XAmzTargetDescribeEndpointsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns information about the endpoints for your account in the current region.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundFault ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_endpoints2(x_amz_target, request_options=request_options))

    async def modify_endpoint2(
        self, x_amz_target: XAmzTargetModifyEndpointOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Modifies the specified endpoint. For a MySQL source or target endpoint, don't explicitly specify the database
        using the DatabaseName request parameter on the ModifyEndpoint API call. Specifying DatabaseName when you modify
        a MySQL endpoint replicates all the task tables to this single database. For MySQL endpoints, you specify the
        database only when you specify the schema in the table-mapping rules of the DMS task.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedFault; InvalidResourceStateFault; KMSKeyNotAccessibleFault;
                ResourceAlreadyExistsFault; ResourceNotFoundFault ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.modify_endpoint2(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncEndpointsWithRawResponse:
        return self._with_raw_response


class EndpointsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_endpoint2(
        self, x_amz_target: XAmzTargetCreateEndpointOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, CreateEndpoint2ErrorBody]:
        """Creates an endpoint using the provided settings. For a MySQL source or target endpoint, don't explicitly
        specify the database using the DatabaseName request parameter on the CreateEndpoint API call. Specifying
        DatabaseName when you create a MySQL endpoint replicates all the task tables to this single database. For MySQL
        endpoints, you specify the database only when you specify the schema in the table-mapping rules of the DMS task.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateEndpoint"),
            headers=[
                param[XAmzTargetCreateEndpointOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_endpoint2_error_mapper,
            request_options=request_options,
        )

    def delete_endpoint2(
        self, x_amz_target: XAmzTargetDeleteEndpointOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteEndpoint2ErrorBody]:
        """Deletes the specified endpoint. All tasks associated with the endpoint must be deleted before you can delete
        the endpoint.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteEndpoint"),
            headers=[
                param[XAmzTargetDeleteEndpointOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_endpoint2_error_mapper,
            request_options=request_options,
        )

    def describe_endpoints2(
        self, x_amz_target: XAmzTargetDescribeEndpointsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeEndpoints2ErrorBody]:
        """Returns information about the endpoints for your account in the current region.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeEndpoints"),
            headers=[
                param[XAmzTargetDescribeEndpointsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_endpoints2_error_mapper,
            request_options=request_options,
        )

    def modify_endpoint2(
        self, x_amz_target: XAmzTargetModifyEndpointOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ModifyEndpoint2ErrorBody]:
        """Modifies the specified endpoint. For a MySQL source or target endpoint, don't explicitly specify the database
        using the DatabaseName request parameter on the ModifyEndpoint API call. Specifying DatabaseName when you modify
        a MySQL endpoint replicates all the task tables to this single database. For MySQL endpoints, you specify the
        database only when you specify the schema in the table-mapping rules of the DMS task.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ModifyEndpoint"),
            headers=[
                param[XAmzTargetModifyEndpointOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=modify_endpoint2_error_mapper,
            request_options=request_options,
        )


class AsyncEndpointsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_endpoint2(
        self, x_amz_target: XAmzTargetCreateEndpointOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, CreateEndpoint2ErrorBody]:
        """Creates an endpoint using the provided settings. For a MySQL source or target endpoint, don't explicitly
        specify the database using the DatabaseName request parameter on the CreateEndpoint API call. Specifying
        DatabaseName when you create a MySQL endpoint replicates all the task tables to this single database. For MySQL
        endpoints, you specify the database only when you specify the schema in the table-mapping rules of the DMS task.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateEndpoint"),
            headers=[
                param[XAmzTargetCreateEndpointOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_endpoint2_error_mapper,
            request_options=request_options,
        )

    async def delete_endpoint2(
        self, x_amz_target: XAmzTargetDeleteEndpointOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteEndpoint2ErrorBody]:
        """Deletes the specified endpoint. All tasks associated with the endpoint must be deleted before you can delete
        the endpoint.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteEndpoint"),
            headers=[
                param[XAmzTargetDeleteEndpointOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_endpoint2_error_mapper,
            request_options=request_options,
        )

    async def describe_endpoints2(
        self,
        x_amz_target: XAmzTargetDescribeEndpointsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeEndpoints2ErrorBody]:
        """Returns information about the endpoints for your account in the current region.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeEndpoints"),
            headers=[
                param[XAmzTargetDescribeEndpointsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_endpoints2_error_mapper,
            request_options=request_options,
        )

    async def modify_endpoint2(
        self, x_amz_target: XAmzTargetModifyEndpointOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ModifyEndpoint2ErrorBody]:
        """Modifies the specified endpoint. For a MySQL source or target endpoint, don't explicitly specify the database
        using the DatabaseName request parameter on the ModifyEndpoint API call. Specifying DatabaseName when you modify
        a MySQL endpoint replicates all the task tables to this single database. For MySQL endpoints, you specify the
        database only when you specify the schema in the table-mapping rules of the DMS task.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ModifyEndpoint"),
            headers=[
                param[XAmzTargetModifyEndpointOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=modify_endpoint2_error_mapper,
            request_options=request_options,
        )
