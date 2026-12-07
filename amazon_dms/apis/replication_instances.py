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
from ..errors.create_replication_instance2_error import (
    CreateReplicationInstance2ErrorBody,
    create_replication_instance2_error_mapper,
)
from ..errors.delete_replication_instance2_error import (
    DeleteReplicationInstance2ErrorBody,
    delete_replication_instance2_error_mapper,
)
from ..errors.describe_replication_instances2_error import (
    DescribeReplicationInstances2ErrorBody,
    describe_replication_instances2_error_mapper,
)
from ..errors.modify_replication_instance2_error import (
    ModifyReplicationInstance2ErrorBody,
    modify_replication_instance2_error_mapper,
)
from ..models.enums.x_amz_target_create_replication_instance import XAmzTargetCreateReplicationInstanceOrStr
from ..models.enums.x_amz_target_delete_replication_instance import XAmzTargetDeleteReplicationInstanceOrStr
from ..models.enums.x_amz_target_describe_replication_instances import XAmzTargetDescribeReplicationInstancesOrStr
from ..models.enums.x_amz_target_modify_replication_instance import XAmzTargetModifyReplicationInstanceOrStr
from ..server.server import Server


class ReplicationInstances:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ReplicationInstancesWithRawResponse(client, server, auth)

    def create_replication_instance2(
        self,
        x_amz_target: XAmzTargetCreateReplicationInstanceOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates the replication instance using the specified parameters. DMS requires that your account have certain
        roles with appropriate permissions before you can create a replication instance. For information on the required
        roles, see Creating the IAM Roles to Use With the CLI and DMS API. For information on the required permissions,
        see IAM Permissions Needed to Use DMS. If you don't specify a version when creating a replication instance, DMS
        will create the instance using the default engine version. For information about the default engine version, see
        Release Notes.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedFault; InsufficientResourceCapacityFault; InvalidResourceStateFault; InvalidSubnet;
                KMSKeyNotAccessibleFault; ReplicationSubnetGroupDoesNotCoverEnoughAZs; ResourceAlreadyExistsFault;
                ResourceNotFoundFault; ResourceQuotaExceededFault; StorageQuotaExceededFault ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.create_replication_instance2(x_amz_target, request_options=request_options)
        )

    def delete_replication_instance2(
        self,
        x_amz_target: XAmzTargetDeleteReplicationInstanceOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified replication instance. You must delete any migration tasks that are associated with the
        replication instance before you can delete it.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidResourceStateFault; ResourceNotFoundFault ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.delete_replication_instance2(x_amz_target, request_options=request_options)
        )

    def describe_replication_instances2(
        self,
        x_amz_target: XAmzTargetDescribeReplicationInstancesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns information about replication instances for your account in the current region.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundFault ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_replication_instances2(x_amz_target, request_options=request_options)
        )

    def modify_replication_instance2(
        self,
        x_amz_target: XAmzTargetModifyReplicationInstanceOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies the replication instance to apply new settings. You can change one or more parameters by specifying
        these parameters and the new values in the request. Some settings are applied during the maintenance window.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedFault; InsufficientResourceCapacityFault; InvalidResourceStateFault;
                ResourceAlreadyExistsFault; ResourceNotFoundFault; StorageQuotaExceededFault;
                UpgradeDependencyFailureFault ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.modify_replication_instance2(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> ReplicationInstancesWithRawResponse:
        return self._with_raw_response


class AsyncReplicationInstances:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncReplicationInstancesWithRawResponse(client, server, auth)

    async def create_replication_instance2(
        self,
        x_amz_target: XAmzTargetCreateReplicationInstanceOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates the replication instance using the specified parameters. DMS requires that your account have certain
        roles with appropriate permissions before you can create a replication instance. For information on the required
        roles, see Creating the IAM Roles to Use With the CLI and DMS API. For information on the required permissions,
        see IAM Permissions Needed to Use DMS. If you don't specify a version when creating a replication instance, DMS
        will create the instance using the default engine version. For information about the default engine version, see
        Release Notes.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedFault; InsufficientResourceCapacityFault; InvalidResourceStateFault; InvalidSubnet;
                KMSKeyNotAccessibleFault; ReplicationSubnetGroupDoesNotCoverEnoughAZs; ResourceAlreadyExistsFault;
                ResourceNotFoundFault; ResourceQuotaExceededFault; StorageQuotaExceededFault ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.create_replication_instance2(x_amz_target, request_options=request_options)
        )

    async def delete_replication_instance2(
        self,
        x_amz_target: XAmzTargetDeleteReplicationInstanceOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified replication instance. You must delete any migration tasks that are associated with the
        replication instance before you can delete it.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidResourceStateFault; ResourceNotFoundFault ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_replication_instance2(x_amz_target, request_options=request_options)
        )

    async def describe_replication_instances2(
        self,
        x_amz_target: XAmzTargetDescribeReplicationInstancesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns information about replication instances for your account in the current region.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundFault ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_replication_instances2(x_amz_target, request_options=request_options)
        )

    async def modify_replication_instance2(
        self,
        x_amz_target: XAmzTargetModifyReplicationInstanceOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies the replication instance to apply new settings. You can change one or more parameters by specifying
        these parameters and the new values in the request. Some settings are applied during the maintenance window.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedFault; InsufficientResourceCapacityFault; InvalidResourceStateFault;
                ResourceAlreadyExistsFault; ResourceNotFoundFault; StorageQuotaExceededFault;
                UpgradeDependencyFailureFault ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.modify_replication_instance2(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncReplicationInstancesWithRawResponse:
        return self._with_raw_response


class ReplicationInstancesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_replication_instance2(
        self,
        x_amz_target: XAmzTargetCreateReplicationInstanceOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateReplicationInstance2ErrorBody]:
        """Creates the replication instance using the specified parameters. DMS requires that your account have certain
        roles with appropriate permissions before you can create a replication instance. For information on the required
        roles, see Creating the IAM Roles to Use With the CLI and DMS API. For information on the required permissions,
        see IAM Permissions Needed to Use DMS. If you don't specify a version when creating a replication instance, DMS
        will create the instance using the default engine version. For information about the default engine version, see
        Release Notes.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateReplicationInstance"),
            headers=[
                param[XAmzTargetCreateReplicationInstanceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_replication_instance2_error_mapper,
            request_options=request_options,
        )

    def delete_replication_instance2(
        self,
        x_amz_target: XAmzTargetDeleteReplicationInstanceOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteReplicationInstance2ErrorBody]:
        """Deletes the specified replication instance. You must delete any migration tasks that are associated with the
        replication instance before you can delete it.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteReplicationInstance"),
            headers=[
                param[XAmzTargetDeleteReplicationInstanceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_replication_instance2_error_mapper,
            request_options=request_options,
        )

    def describe_replication_instances2(
        self,
        x_amz_target: XAmzTargetDescribeReplicationInstancesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeReplicationInstances2ErrorBody]:
        """Returns information about replication instances for your account in the current region.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeReplicationInstances"),
            headers=[
                param[XAmzTargetDescribeReplicationInstancesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_replication_instances2_error_mapper,
            request_options=request_options,
        )

    def modify_replication_instance2(
        self,
        x_amz_target: XAmzTargetModifyReplicationInstanceOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ModifyReplicationInstance2ErrorBody]:
        """Modifies the replication instance to apply new settings. You can change one or more parameters by specifying
        these parameters and the new values in the request. Some settings are applied during the maintenance window.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ModifyReplicationInstance"),
            headers=[
                param[XAmzTargetModifyReplicationInstanceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=modify_replication_instance2_error_mapper,
            request_options=request_options,
        )


class AsyncReplicationInstancesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_replication_instance2(
        self,
        x_amz_target: XAmzTargetCreateReplicationInstanceOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateReplicationInstance2ErrorBody]:
        """Creates the replication instance using the specified parameters. DMS requires that your account have certain
        roles with appropriate permissions before you can create a replication instance. For information on the required
        roles, see Creating the IAM Roles to Use With the CLI and DMS API. For information on the required permissions,
        see IAM Permissions Needed to Use DMS. If you don't specify a version when creating a replication instance, DMS
        will create the instance using the default engine version. For information about the default engine version, see
        Release Notes.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateReplicationInstance"),
            headers=[
                param[XAmzTargetCreateReplicationInstanceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_replication_instance2_error_mapper,
            request_options=request_options,
        )

    async def delete_replication_instance2(
        self,
        x_amz_target: XAmzTargetDeleteReplicationInstanceOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteReplicationInstance2ErrorBody]:
        """Deletes the specified replication instance. You must delete any migration tasks that are associated with the
        replication instance before you can delete it.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteReplicationInstance"),
            headers=[
                param[XAmzTargetDeleteReplicationInstanceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_replication_instance2_error_mapper,
            request_options=request_options,
        )

    async def describe_replication_instances2(
        self,
        x_amz_target: XAmzTargetDescribeReplicationInstancesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeReplicationInstances2ErrorBody]:
        """Returns information about replication instances for your account in the current region.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeReplicationInstances"),
            headers=[
                param[XAmzTargetDescribeReplicationInstancesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_replication_instances2_error_mapper,
            request_options=request_options,
        )

    async def modify_replication_instance2(
        self,
        x_amz_target: XAmzTargetModifyReplicationInstanceOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ModifyReplicationInstance2ErrorBody]:
        """Modifies the replication instance to apply new settings. You can change one or more parameters by specifying
        these parameters and the new values in the request. Some settings are applied during the maintenance window.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ModifyReplicationInstance"),
            headers=[
                param[XAmzTargetModifyReplicationInstanceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=modify_replication_instance2_error_mapper,
            request_options=request_options,
        )
