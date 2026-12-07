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
from ..errors.create_replication_task2_error import (
    CreateReplicationTask2ErrorBody,
    create_replication_task2_error_mapper,
)
from ..errors.delete_replication_task2_error import (
    DeleteReplicationTask2ErrorBody,
    delete_replication_task2_error_mapper,
)
from ..errors.describe_replication_tasks2_error import (
    DescribeReplicationTasks2ErrorBody,
    describe_replication_tasks2_error_mapper,
)
from ..errors.modify_replication_task2_error import (
    ModifyReplicationTask2ErrorBody,
    modify_replication_task2_error_mapper,
)
from ..errors.start_replication_task2_error import StartReplicationTask2ErrorBody, start_replication_task2_error_mapper
from ..errors.stop_replication_task2_error import StopReplicationTask2ErrorBody, stop_replication_task2_error_mapper
from ..models.enums.x_amz_target_create_replication_task import XAmzTargetCreateReplicationTaskOrStr
from ..models.enums.x_amz_target_delete_replication_task import XAmzTargetDeleteReplicationTaskOrStr
from ..models.enums.x_amz_target_describe_replication_tasks import XAmzTargetDescribeReplicationTasksOrStr
from ..models.enums.x_amz_target_modify_replication_task import XAmzTargetModifyReplicationTaskOrStr
from ..models.enums.x_amz_target_start_replication_task import XAmzTargetStartReplicationTaskOrStr
from ..models.enums.x_amz_target_stop_replication_task import XAmzTargetStopReplicationTaskOrStr
from ..server.server import Server


class ReplicationTasks:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ReplicationTasksWithRawResponse(client, server, auth)

    def create_replication_task2(
        self, x_amz_target: XAmzTargetCreateReplicationTaskOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Creates a replication task using the specified parameters.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedFault; InvalidResourceStateFault; KMSKeyNotAccessibleFault;
                ResourceAlreadyExistsFault; ResourceNotFoundFault; ResourceQuotaExceededFault ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.create_replication_task2(x_amz_target, request_options=request_options))

    def delete_replication_task2(
        self, x_amz_target: XAmzTargetDeleteReplicationTaskOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes the specified replication task.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidResourceStateFault; ResourceNotFoundFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_replication_task2(x_amz_target, request_options=request_options))

    def describe_replication_tasks2(
        self,
        x_amz_target: XAmzTargetDescribeReplicationTasksOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns information about replication tasks for your account in the current region.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundFault ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_replication_tasks2(x_amz_target, request_options=request_options)
        )

    def modify_replication_task2(
        self, x_amz_target: XAmzTargetModifyReplicationTaskOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Modifies the specified replication task. You can't modify the task endpoints. The task must be stopped before
        you can modify it. For more information about DMS tasks, see Working with Migration Tasks in the Database
        Migration Service User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidResourceStateFault; KMSKeyNotAccessibleFault; ResourceAlreadyExistsFault;
                ResourceNotFoundFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.modify_replication_task2(x_amz_target, request_options=request_options))

    def start_replication_task2(
        self, x_amz_target: XAmzTargetStartReplicationTaskOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Starts the replication task. For more information about DMS tasks, see Working with Migration Tasks in the
        Database Migration Service User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedFault; InvalidResourceStateFault; ResourceNotFoundFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.start_replication_task2(x_amz_target, request_options=request_options))

    def stop_replication_task2(
        self, x_amz_target: XAmzTargetStopReplicationTaskOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Stops the replication task.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidResourceStateFault; ResourceNotFoundFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.stop_replication_task2(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> ReplicationTasksWithRawResponse:
        return self._with_raw_response


class AsyncReplicationTasks:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncReplicationTasksWithRawResponse(client, server, auth)

    async def create_replication_task2(
        self,
        x_amz_target: XAmzTargetCreateReplicationTaskOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a replication task using the specified parameters.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedFault; InvalidResourceStateFault; KMSKeyNotAccessibleFault;
                ResourceAlreadyExistsFault; ResourceNotFoundFault; ResourceQuotaExceededFault ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.create_replication_task2(x_amz_target, request_options=request_options)
        )

    async def delete_replication_task2(
        self,
        x_amz_target: XAmzTargetDeleteReplicationTaskOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified replication task.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidResourceStateFault; ResourceNotFoundFault ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_replication_task2(x_amz_target, request_options=request_options)
        )

    async def describe_replication_tasks2(
        self,
        x_amz_target: XAmzTargetDescribeReplicationTasksOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns information about replication tasks for your account in the current region.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundFault ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_replication_tasks2(x_amz_target, request_options=request_options)
        )

    async def modify_replication_task2(
        self,
        x_amz_target: XAmzTargetModifyReplicationTaskOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies the specified replication task. You can't modify the task endpoints. The task must be stopped before
        you can modify it. For more information about DMS tasks, see Working with Migration Tasks in the Database
        Migration Service User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidResourceStateFault; KMSKeyNotAccessibleFault; ResourceAlreadyExistsFault;
                ResourceNotFoundFault ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.modify_replication_task2(x_amz_target, request_options=request_options)
        )

    async def start_replication_task2(
        self,
        x_amz_target: XAmzTargetStartReplicationTaskOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Starts the replication task. For more information about DMS tasks, see Working with Migration Tasks in the
        Database Migration Service User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedFault; InvalidResourceStateFault; ResourceNotFoundFault ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.start_replication_task2(x_amz_target, request_options=request_options)
        )

    async def stop_replication_task2(
        self,
        x_amz_target: XAmzTargetStopReplicationTaskOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Stops the replication task.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidResourceStateFault; ResourceNotFoundFault ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.stop_replication_task2(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncReplicationTasksWithRawResponse:
        return self._with_raw_response


class ReplicationTasksWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_replication_task2(
        self, x_amz_target: XAmzTargetCreateReplicationTaskOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, CreateReplicationTask2ErrorBody]:
        """Creates a replication task using the specified parameters.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateReplicationTask"),
            headers=[
                param[XAmzTargetCreateReplicationTaskOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_replication_task2_error_mapper,
            request_options=request_options,
        )

    def delete_replication_task2(
        self, x_amz_target: XAmzTargetDeleteReplicationTaskOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteReplicationTask2ErrorBody]:
        """Deletes the specified replication task.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteReplicationTask"),
            headers=[
                param[XAmzTargetDeleteReplicationTaskOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_replication_task2_error_mapper,
            request_options=request_options,
        )

    def describe_replication_tasks2(
        self,
        x_amz_target: XAmzTargetDescribeReplicationTasksOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeReplicationTasks2ErrorBody]:
        """Returns information about replication tasks for your account in the current region.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeReplicationTasks"),
            headers=[
                param[XAmzTargetDescribeReplicationTasksOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_replication_tasks2_error_mapper,
            request_options=request_options,
        )

    def modify_replication_task2(
        self, x_amz_target: XAmzTargetModifyReplicationTaskOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ModifyReplicationTask2ErrorBody]:
        """Modifies the specified replication task. You can't modify the task endpoints. The task must be stopped before
        you can modify it. For more information about DMS tasks, see Working with Migration Tasks in the Database
        Migration Service User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ModifyReplicationTask"),
            headers=[
                param[XAmzTargetModifyReplicationTaskOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=modify_replication_task2_error_mapper,
            request_options=request_options,
        )

    def start_replication_task2(
        self, x_amz_target: XAmzTargetStartReplicationTaskOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, StartReplicationTask2ErrorBody]:
        """Starts the replication task. For more information about DMS tasks, see Working with Migration Tasks in the
        Database Migration Service User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#StartReplicationTask"),
            headers=[
                param[XAmzTargetStartReplicationTaskOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=start_replication_task2_error_mapper,
            request_options=request_options,
        )

    def stop_replication_task2(
        self, x_amz_target: XAmzTargetStopReplicationTaskOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, StopReplicationTask2ErrorBody]:
        """Stops the replication task.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#StopReplicationTask"),
            headers=[
                param[XAmzTargetStopReplicationTaskOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=stop_replication_task2_error_mapper,
            request_options=request_options,
        )


class AsyncReplicationTasksWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_replication_task2(
        self,
        x_amz_target: XAmzTargetCreateReplicationTaskOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateReplicationTask2ErrorBody]:
        """Creates a replication task using the specified parameters.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateReplicationTask"),
            headers=[
                param[XAmzTargetCreateReplicationTaskOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_replication_task2_error_mapper,
            request_options=request_options,
        )

    async def delete_replication_task2(
        self,
        x_amz_target: XAmzTargetDeleteReplicationTaskOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteReplicationTask2ErrorBody]:
        """Deletes the specified replication task.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteReplicationTask"),
            headers=[
                param[XAmzTargetDeleteReplicationTaskOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_replication_task2_error_mapper,
            request_options=request_options,
        )

    async def describe_replication_tasks2(
        self,
        x_amz_target: XAmzTargetDescribeReplicationTasksOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeReplicationTasks2ErrorBody]:
        """Returns information about replication tasks for your account in the current region.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeReplicationTasks"),
            headers=[
                param[XAmzTargetDescribeReplicationTasksOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_replication_tasks2_error_mapper,
            request_options=request_options,
        )

    async def modify_replication_task2(
        self,
        x_amz_target: XAmzTargetModifyReplicationTaskOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ModifyReplicationTask2ErrorBody]:
        """Modifies the specified replication task. You can't modify the task endpoints. The task must be stopped before
        you can modify it. For more information about DMS tasks, see Working with Migration Tasks in the Database
        Migration Service User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ModifyReplicationTask"),
            headers=[
                param[XAmzTargetModifyReplicationTaskOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=modify_replication_task2_error_mapper,
            request_options=request_options,
        )

    async def start_replication_task2(
        self,
        x_amz_target: XAmzTargetStartReplicationTaskOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, StartReplicationTask2ErrorBody]:
        """Starts the replication task. For more information about DMS tasks, see Working with Migration Tasks in the
        Database Migration Service User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#StartReplicationTask"),
            headers=[
                param[XAmzTargetStartReplicationTaskOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=start_replication_task2_error_mapper,
            request_options=request_options,
        )

    async def stop_replication_task2(
        self,
        x_amz_target: XAmzTargetStopReplicationTaskOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, StopReplicationTask2ErrorBody]:
        """Stops the replication task.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#StopReplicationTask"),
            headers=[
                param[XAmzTargetStopReplicationTaskOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=stop_replication_task2_error_mapper,
            request_options=request_options,
        )
