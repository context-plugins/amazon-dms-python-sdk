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
from ..errors.create_replication_config_error import (
    CreateReplicationConfigErrorBody,
    create_replication_config_error_mapper,
)
from ..errors.delete_replication_config_error import (
    DeleteReplicationConfigErrorBody,
    delete_replication_config_error_mapper,
)
from ..errors.describe_replication_configs_error import (
    DescribeReplicationConfigsErrorBody,
    describe_replication_configs_error_mapper,
)
from ..errors.modify_replication_config_error import (
    ModifyReplicationConfigErrorBody,
    modify_replication_config_error_mapper,
)
from ..models.enums.x_amz_target_aws_database_migration_service_replication_config_api import (
    XAmzTargetAwsDatabaseMigrationServiceReplicationConfigApiOrStr,
)
from ..models.enums.x_amz_target_delete_replication_config import XAmzTargetDeleteReplicationConfigOrStr
from ..models.enums.x_amz_target_describe_replication_configs import XAmzTargetDescribeReplicationConfigsOrStr
from ..models.enums.x_amz_target_modify_replication_config import XAmzTargetModifyReplicationConfigOrStr
from ..server.server import Server


class ReplicationConfigApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ReplicationConfigApiWithRawResponse(client, server, auth)

    def create_replication_config(
        self,
        x_amz_target: XAmzTargetAwsDatabaseMigrationServiceReplicationConfigApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a configuration that you can later provide to configure and start an DMS Serverless replication. You
        can also provide options to validate the configuration inputs before you start the replication.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedFault; InvalidResourceStateFault; InvalidSubnet; KMSKeyNotAccessibleFault;
                ReplicationSubnetGroupDoesNotCoverEnoughAZs; ResourceAlreadyExistsFault; ResourceNotFoundFault;
                ResourceQuotaExceededFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_replication_config(x_amz_target, request_options=request_options))

    def delete_replication_config(
        self,
        x_amz_target: XAmzTargetDeleteReplicationConfigOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes an DMS Serverless replication configuration. This effectively deprovisions any and all replications
        that use this configuration. You can't delete the configuration for an DMS Serverless replication that is
        ongoing. You can delete the configuration when the replication is in a non-RUNNING and non-STARTING state.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedFault; InvalidResourceStateFault; ResourceNotFoundFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_replication_config(x_amz_target, request_options=request_options))

    def describe_replication_configs(
        self,
        x_amz_target: XAmzTargetDescribeReplicationConfigsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns one or more existing DMS Serverless replication configurations as a list of structures.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundFault ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_replication_configs(x_amz_target, request_options=request_options)
        )

    def modify_replication_config(
        self,
        x_amz_target: XAmzTargetModifyReplicationConfigOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies an existing DMS Serverless replication configuration that you can use to start a replication. This
        command includes input validation and logic to check the state of any replication that uses this configuration.
        You can only modify a replication configuration before any replication that uses it has started. As soon as you
        have initially started a replication with a given configuiration, you can't modify that configuration, even if
        you stop it. Other run statuses that allow you to run this command include FAILED and CREATED. A provisioning
        state that allows you to run this command is FAILED_PROVISION.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedFault; InvalidResourceStateFault; InvalidSubnet; KMSKeyNotAccessibleFault;
                ReplicationSubnetGroupDoesNotCoverEnoughAZs; ResourceNotFoundFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.modify_replication_config(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> ReplicationConfigApiWithRawResponse:
        return self._with_raw_response


class AsyncReplicationConfigApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncReplicationConfigApiWithRawResponse(client, server, auth)

    async def create_replication_config(
        self,
        x_amz_target: XAmzTargetAwsDatabaseMigrationServiceReplicationConfigApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a configuration that you can later provide to configure and start an DMS Serverless replication. You
        can also provide options to validate the configuration inputs before you start the replication.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedFault; InvalidResourceStateFault; InvalidSubnet; KMSKeyNotAccessibleFault;
                ReplicationSubnetGroupDoesNotCoverEnoughAZs; ResourceAlreadyExistsFault; ResourceNotFoundFault;
                ResourceQuotaExceededFault ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.create_replication_config(x_amz_target, request_options=request_options)
        )

    async def delete_replication_config(
        self,
        x_amz_target: XAmzTargetDeleteReplicationConfigOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes an DMS Serverless replication configuration. This effectively deprovisions any and all replications
        that use this configuration. You can't delete the configuration for an DMS Serverless replication that is
        ongoing. You can delete the configuration when the replication is in a non-RUNNING and non-STARTING state.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedFault; InvalidResourceStateFault; ResourceNotFoundFault ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_replication_config(x_amz_target, request_options=request_options)
        )

    async def describe_replication_configs(
        self,
        x_amz_target: XAmzTargetDescribeReplicationConfigsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns one or more existing DMS Serverless replication configurations as a list of structures.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundFault ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_replication_configs(x_amz_target, request_options=request_options)
        )

    async def modify_replication_config(
        self,
        x_amz_target: XAmzTargetModifyReplicationConfigOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies an existing DMS Serverless replication configuration that you can use to start a replication. This
        command includes input validation and logic to check the state of any replication that uses this configuration.
        You can only modify a replication configuration before any replication that uses it has started. As soon as you
        have initially started a replication with a given configuiration, you can't modify that configuration, even if
        you stop it. Other run statuses that allow you to run this command include FAILED and CREATED. A provisioning
        state that allows you to run this command is FAILED_PROVISION.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedFault; InvalidResourceStateFault; InvalidSubnet; KMSKeyNotAccessibleFault;
                ReplicationSubnetGroupDoesNotCoverEnoughAZs; ResourceNotFoundFault ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.modify_replication_config(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncReplicationConfigApiWithRawResponse:
        return self._with_raw_response


class ReplicationConfigApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_replication_config(
        self,
        x_amz_target: XAmzTargetAwsDatabaseMigrationServiceReplicationConfigApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateReplicationConfigErrorBody]:
        """Creates a configuration that you can later provide to configure and start an DMS Serverless replication. You
        can also provide options to validate the configuration inputs before you start the replication.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateReplicationConfig"),
            headers=[
                param[XAmzTargetAwsDatabaseMigrationServiceReplicationConfigApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_replication_config_error_mapper,
            request_options=request_options,
        )

    def delete_replication_config(
        self,
        x_amz_target: XAmzTargetDeleteReplicationConfigOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteReplicationConfigErrorBody]:
        """Deletes an DMS Serverless replication configuration. This effectively deprovisions any and all replications
        that use this configuration. You can't delete the configuration for an DMS Serverless replication that is
        ongoing. You can delete the configuration when the replication is in a non-RUNNING and non-STARTING state.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteReplicationConfig"),
            headers=[
                param[XAmzTargetDeleteReplicationConfigOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_replication_config_error_mapper,
            request_options=request_options,
        )

    def describe_replication_configs(
        self,
        x_amz_target: XAmzTargetDescribeReplicationConfigsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeReplicationConfigsErrorBody]:
        """Returns one or more existing DMS Serverless replication configurations as a list of structures.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeReplicationConfigs"),
            headers=[
                param[XAmzTargetDescribeReplicationConfigsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_replication_configs_error_mapper,
            request_options=request_options,
        )

    def modify_replication_config(
        self,
        x_amz_target: XAmzTargetModifyReplicationConfigOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ModifyReplicationConfigErrorBody]:
        """Modifies an existing DMS Serverless replication configuration that you can use to start a replication. This
        command includes input validation and logic to check the state of any replication that uses this configuration.
        You can only modify a replication configuration before any replication that uses it has started. As soon as you
        have initially started a replication with a given configuiration, you can't modify that configuration, even if
        you stop it. Other run statuses that allow you to run this command include FAILED and CREATED. A provisioning
        state that allows you to run this command is FAILED_PROVISION.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ModifyReplicationConfig"),
            headers=[
                param[XAmzTargetModifyReplicationConfigOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=modify_replication_config_error_mapper,
            request_options=request_options,
        )


class AsyncReplicationConfigApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_replication_config(
        self,
        x_amz_target: XAmzTargetAwsDatabaseMigrationServiceReplicationConfigApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateReplicationConfigErrorBody]:
        """Creates a configuration that you can later provide to configure and start an DMS Serverless replication. You
        can also provide options to validate the configuration inputs before you start the replication.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateReplicationConfig"),
            headers=[
                param[XAmzTargetAwsDatabaseMigrationServiceReplicationConfigApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_replication_config_error_mapper,
            request_options=request_options,
        )

    async def delete_replication_config(
        self,
        x_amz_target: XAmzTargetDeleteReplicationConfigOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteReplicationConfigErrorBody]:
        """Deletes an DMS Serverless replication configuration. This effectively deprovisions any and all replications
        that use this configuration. You can't delete the configuration for an DMS Serverless replication that is
        ongoing. You can delete the configuration when the replication is in a non-RUNNING and non-STARTING state.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteReplicationConfig"),
            headers=[
                param[XAmzTargetDeleteReplicationConfigOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_replication_config_error_mapper,
            request_options=request_options,
        )

    async def describe_replication_configs(
        self,
        x_amz_target: XAmzTargetDescribeReplicationConfigsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeReplicationConfigsErrorBody]:
        """Returns one or more existing DMS Serverless replication configurations as a list of structures.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeReplicationConfigs"),
            headers=[
                param[XAmzTargetDescribeReplicationConfigsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_replication_configs_error_mapper,
            request_options=request_options,
        )

    async def modify_replication_config(
        self,
        x_amz_target: XAmzTargetModifyReplicationConfigOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ModifyReplicationConfigErrorBody]:
        """Modifies an existing DMS Serverless replication configuration that you can use to start a replication. This
        command includes input validation and logic to check the state of any replication that uses this configuration.
        You can only modify a replication configuration before any replication that uses it has started. As soon as you
        have initially started a replication with a given configuiration, you can't modify that configuration, even if
        you stop it. Other run statuses that allow you to run this command include FAILED and CREATED. A provisioning
        state that allows you to run this command is FAILED_PROVISION.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ModifyReplicationConfig"),
            headers=[
                param[XAmzTargetModifyReplicationConfigOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=modify_replication_config_error_mapper,
            request_options=request_options,
        )
