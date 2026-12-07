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
from ..errors.describe_replications_error import DescribeReplicationsErrorBody, describe_replications_error_mapper
from ..errors.start_replication_error import StartReplicationErrorBody, start_replication_error_mapper
from ..errors.stop_replication_error import StopReplicationErrorBody, stop_replication_error_mapper
from ..models.enums.x_amz_target_aws_database_migration_service_replication_api import (
    XAmzTargetAwsDatabaseMigrationServiceReplicationApiOrStr,
)
from ..models.enums.x_amz_target_start_replication import XAmzTargetStartReplicationOrStr
from ..models.enums.x_amz_target_stop_replication import XAmzTargetStopReplicationOrStr
from ..server.server import Server


class ReplicationApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ReplicationApiWithRawResponse(client, server, auth)

    def describe_replications(
        self,
        x_amz_target: XAmzTargetAwsDatabaseMigrationServiceReplicationApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Provides details on replication progress by returning status information for one or more provisioned DMS
        Serverless replications.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_replications(x_amz_target, request_options=request_options))

    def start_replication(
        self, x_amz_target: XAmzTargetStartReplicationOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """For a given DMS Serverless replication configuration, DMS connects to the source endpoint and collects the
        metadata to analyze the replication workload. Using this metadata, DMS then computes and provisions the required
        capacity and starts replicating to the target endpoint using the server resources that DMS has provisioned for
        the DMS Serverless replication.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedFault; InvalidResourceStateFault; ResourceNotFoundFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.start_replication(x_amz_target, request_options=request_options))

    def stop_replication(
        self, x_amz_target: XAmzTargetStopReplicationOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """For a given DMS Serverless replication configuration, DMS stops any and all ongoing DMS Serverless
        replications. This command doesn't deprovision the stopped replications.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedFault; InvalidResourceStateFault; ResourceNotFoundFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.stop_replication(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> ReplicationApiWithRawResponse:
        return self._with_raw_response


class AsyncReplicationApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncReplicationApiWithRawResponse(client, server, auth)

    async def describe_replications(
        self,
        x_amz_target: XAmzTargetAwsDatabaseMigrationServiceReplicationApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Provides details on replication progress by returning status information for one or more provisioned DMS
        Serverless replications.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundFault ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_replications(x_amz_target, request_options=request_options)
        )

    async def start_replication(
        self, x_amz_target: XAmzTargetStartReplicationOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """For a given DMS Serverless replication configuration, DMS connects to the source endpoint and collects the
        metadata to analyze the replication workload. Using this metadata, DMS then computes and provisions the required
        capacity and starts replicating to the target endpoint using the server resources that DMS has provisioned for
        the DMS Serverless replication.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedFault; InvalidResourceStateFault; ResourceNotFoundFault ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.start_replication(x_amz_target, request_options=request_options))

    async def stop_replication(
        self, x_amz_target: XAmzTargetStopReplicationOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """For a given DMS Serverless replication configuration, DMS stops any and all ongoing DMS Serverless
        replications. This command doesn't deprovision the stopped replications.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedFault; InvalidResourceStateFault; ResourceNotFoundFault ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.stop_replication(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncReplicationApiWithRawResponse:
        return self._with_raw_response


class ReplicationApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def describe_replications(
        self,
        x_amz_target: XAmzTargetAwsDatabaseMigrationServiceReplicationApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeReplicationsErrorBody]:
        """Provides details on replication progress by returning status information for one or more provisioned DMS
        Serverless replications.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeReplications"),
            headers=[
                param[XAmzTargetAwsDatabaseMigrationServiceReplicationApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_replications_error_mapper,
            request_options=request_options,
        )

    def start_replication(
        self, x_amz_target: XAmzTargetStartReplicationOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, StartReplicationErrorBody]:
        """For a given DMS Serverless replication configuration, DMS connects to the source endpoint and collects the
        metadata to analyze the replication workload. Using this metadata, DMS then computes and provisions the required
        capacity and starts replicating to the target endpoint using the server resources that DMS has provisioned for
        the DMS Serverless replication.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#StartReplication"),
            headers=[
                param[XAmzTargetStartReplicationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=start_replication_error_mapper,
            request_options=request_options,
        )

    def stop_replication(
        self, x_amz_target: XAmzTargetStopReplicationOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, StopReplicationErrorBody]:
        """For a given DMS Serverless replication configuration, DMS stops any and all ongoing DMS Serverless
        replications. This command doesn't deprovision the stopped replications.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#StopReplication"),
            headers=[
                param[XAmzTargetStopReplicationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=stop_replication_error_mapper,
            request_options=request_options,
        )


class AsyncReplicationApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def describe_replications(
        self,
        x_amz_target: XAmzTargetAwsDatabaseMigrationServiceReplicationApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeReplicationsErrorBody]:
        """Provides details on replication progress by returning status information for one or more provisioned DMS
        Serverless replications.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeReplications"),
            headers=[
                param[XAmzTargetAwsDatabaseMigrationServiceReplicationApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_replications_error_mapper,
            request_options=request_options,
        )

    async def start_replication(
        self, x_amz_target: XAmzTargetStartReplicationOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, StartReplicationErrorBody]:
        """For a given DMS Serverless replication configuration, DMS connects to the source endpoint and collects the
        metadata to analyze the replication workload. Using this metadata, DMS then computes and provisions the required
        capacity and starts replicating to the target endpoint using the server resources that DMS has provisioned for
        the DMS Serverless replication.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#StartReplication"),
            headers=[
                param[XAmzTargetStartReplicationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=start_replication_error_mapper,
            request_options=request_options,
        )

    async def stop_replication(
        self, x_amz_target: XAmzTargetStopReplicationOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, StopReplicationErrorBody]:
        """For a given DMS Serverless replication configuration, DMS stops any and all ongoing DMS Serverless
        replications. This command doesn't deprovision the stopped replications.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#StopReplication"),
            headers=[
                param[XAmzTargetStopReplicationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=stop_replication_error_mapper,
            request_options=request_options,
        )
