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
from ..errors.cancel_metadata_model_creation_error import (
    CancelMetadataModelCreationErrorBody,
    cancel_metadata_model_creation_error_mapper,
)
from ..errors.describe_metadata_model_creations_error import (
    DescribeMetadataModelCreationsErrorBody,
    describe_metadata_model_creations_error_mapper,
)
from ..errors.start_metadata_model_creation_error import (
    StartMetadataModelCreationErrorBody,
    start_metadata_model_creation_error_mapper,
)
from ..models.enums.x_amz_target_aws_database_migration_service_metadata_model_creation_api import (
    XAmzTargetAwsDatabaseMigrationServiceMetadataModelCreationApiOrStr,
)
from ..models.enums.x_amz_target_describe_metadata_model_creations import XAmzTargetDescribeMetadataModelCreationsOrStr
from ..models.enums.x_amz_target_start_metadata_model_creation import XAmzTargetStartMetadataModelCreationOrStr
from ..server.server import Server


class MetadataModelCreation:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = MetadataModelCreationWithRawResponse(client, server, auth)

    def cancel_metadata_model_creation(
        self,
        x_amz_target: XAmzTargetAwsDatabaseMigrationServiceMetadataModelCreationApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Cancels a single metadata model creation operation that was started with StartMetadataModelCreation. Required
        permissions: dms:CancelMetadataModelCreation. For more information, see Actions, resources, and condition keys
        for Database Migration Service.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedFault; InvalidResourceStateFault; ResourceNotFoundFault ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.cancel_metadata_model_creation(x_amz_target, request_options=request_options)
        )

    def describe_metadata_model_creations(
        self,
        x_amz_target: XAmzTargetDescribeMetadataModelCreationsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a paginated list of metadata model creation requests for a migration project, initiated by
        StartMetadataModelCreation. To cancel a queued or in-progress request, call CancelMetadataModelCreation.
        Required permissions: dms:DescribeMetadataModelCreations. For more information, see Actions, resources, and
        condition keys for Database Migration Service.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedFault; ResourceNotFoundFault ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_metadata_model_creations(x_amz_target, request_options=request_options)
        )

    def start_metadata_model_creation(
        self,
        x_amz_target: XAmzTargetStartMetadataModelCreationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Queues the creation of a metadata model in the source metadata tree. If other requests created by Start*
        operations are already in the migration project's queue, the creation begins after they complete. This operation
        supports only Microsoft SQL Server to Aurora PostgreSQL and Microsoft SQL Server to Amazon RDS for PostgreSQL
        conversion paths. To check the status of the creation request, call DescribeMetadataModelCreations using the
        returned RequestIdentifier as a filter. To cancel a queued or in-progress request, call
        CancelMetadataModelCreation with the returned RequestIdentifier. Calling StartMetadataModelImport with Refresh
        deletes metadata models created by this operation. After the creation completes successfully: To evaluate
        conversion complexity, call StartMetadataModelAssessment. To convert to the target database format, call
        StartMetadataModelConversion. Required permissions: dms:StartMetadataModelCreation. For more information, see
        Actions, resources, and condition keys for Database Migration Service.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedFault; ResourceAlreadyExistsFault; ResourceNotFoundFault; ResourceQuotaExceededFault
                ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.start_metadata_model_creation(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> MetadataModelCreationWithRawResponse:
        return self._with_raw_response


class AsyncMetadataModelCreation:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncMetadataModelCreationWithRawResponse(client, server, auth)

    async def cancel_metadata_model_creation(
        self,
        x_amz_target: XAmzTargetAwsDatabaseMigrationServiceMetadataModelCreationApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Cancels a single metadata model creation operation that was started with StartMetadataModelCreation. Required
        permissions: dms:CancelMetadataModelCreation. For more information, see Actions, resources, and condition keys
        for Database Migration Service.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedFault; InvalidResourceStateFault; ResourceNotFoundFault ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.cancel_metadata_model_creation(x_amz_target, request_options=request_options)
        )

    async def describe_metadata_model_creations(
        self,
        x_amz_target: XAmzTargetDescribeMetadataModelCreationsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a paginated list of metadata model creation requests for a migration project, initiated by
        StartMetadataModelCreation. To cancel a queued or in-progress request, call CancelMetadataModelCreation.
        Required permissions: dms:DescribeMetadataModelCreations. For more information, see Actions, resources, and
        condition keys for Database Migration Service.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedFault; ResourceNotFoundFault ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_metadata_model_creations(
                x_amz_target, request_options=request_options
            ),
        )

    async def start_metadata_model_creation(
        self,
        x_amz_target: XAmzTargetStartMetadataModelCreationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Queues the creation of a metadata model in the source metadata tree. If other requests created by Start*
        operations are already in the migration project's queue, the creation begins after they complete. This operation
        supports only Microsoft SQL Server to Aurora PostgreSQL and Microsoft SQL Server to Amazon RDS for PostgreSQL
        conversion paths. To check the status of the creation request, call DescribeMetadataModelCreations using the
        returned RequestIdentifier as a filter. To cancel a queued or in-progress request, call
        CancelMetadataModelCreation with the returned RequestIdentifier. Calling StartMetadataModelImport with Refresh
        deletes metadata models created by this operation. After the creation completes successfully: To evaluate
        conversion complexity, call StartMetadataModelAssessment. To convert to the target database format, call
        StartMetadataModelConversion. Required permissions: dms:StartMetadataModelCreation. For more information, see
        Actions, resources, and condition keys for Database Migration Service.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedFault; ResourceAlreadyExistsFault; ResourceNotFoundFault; ResourceQuotaExceededFault
                ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.start_metadata_model_creation(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncMetadataModelCreationWithRawResponse:
        return self._with_raw_response


class MetadataModelCreationWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def cancel_metadata_model_creation(
        self,
        x_amz_target: XAmzTargetAwsDatabaseMigrationServiceMetadataModelCreationApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CancelMetadataModelCreationErrorBody]:
        """Cancels a single metadata model creation operation that was started with StartMetadataModelCreation. Required
        permissions: dms:CancelMetadataModelCreation. For more information, see Actions, resources, and condition keys
        for Database Migration Service.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CancelMetadataModelCreation"),
            headers=[
                param[XAmzTargetAwsDatabaseMigrationServiceMetadataModelCreationApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=cancel_metadata_model_creation_error_mapper,
            request_options=request_options,
        )

    def describe_metadata_model_creations(
        self,
        x_amz_target: XAmzTargetDescribeMetadataModelCreationsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeMetadataModelCreationsErrorBody]:
        """Returns a paginated list of metadata model creation requests for a migration project, initiated by
        StartMetadataModelCreation. To cancel a queued or in-progress request, call CancelMetadataModelCreation.
        Required permissions: dms:DescribeMetadataModelCreations. For more information, see Actions, resources, and
        condition keys for Database Migration Service.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeMetadataModelCreations"),
            headers=[
                param[XAmzTargetDescribeMetadataModelCreationsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_metadata_model_creations_error_mapper,
            request_options=request_options,
        )

    def start_metadata_model_creation(
        self,
        x_amz_target: XAmzTargetStartMetadataModelCreationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, StartMetadataModelCreationErrorBody]:
        """Queues the creation of a metadata model in the source metadata tree. If other requests created by Start*
        operations are already in the migration project's queue, the creation begins after they complete. This operation
        supports only Microsoft SQL Server to Aurora PostgreSQL and Microsoft SQL Server to Amazon RDS for PostgreSQL
        conversion paths. To check the status of the creation request, call DescribeMetadataModelCreations using the
        returned RequestIdentifier as a filter. To cancel a queued or in-progress request, call
        CancelMetadataModelCreation with the returned RequestIdentifier. Calling StartMetadataModelImport with Refresh
        deletes metadata models created by this operation. After the creation completes successfully: To evaluate
        conversion complexity, call StartMetadataModelAssessment. To convert to the target database format, call
        StartMetadataModelConversion. Required permissions: dms:StartMetadataModelCreation. For more information, see
        Actions, resources, and condition keys for Database Migration Service.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#StartMetadataModelCreation"),
            headers=[
                param[XAmzTargetStartMetadataModelCreationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=start_metadata_model_creation_error_mapper,
            request_options=request_options,
        )


class AsyncMetadataModelCreationWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def cancel_metadata_model_creation(
        self,
        x_amz_target: XAmzTargetAwsDatabaseMigrationServiceMetadataModelCreationApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CancelMetadataModelCreationErrorBody]:
        """Cancels a single metadata model creation operation that was started with StartMetadataModelCreation. Required
        permissions: dms:CancelMetadataModelCreation. For more information, see Actions, resources, and condition keys
        for Database Migration Service.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CancelMetadataModelCreation"),
            headers=[
                param[XAmzTargetAwsDatabaseMigrationServiceMetadataModelCreationApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=cancel_metadata_model_creation_error_mapper,
            request_options=request_options,
        )

    async def describe_metadata_model_creations(
        self,
        x_amz_target: XAmzTargetDescribeMetadataModelCreationsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeMetadataModelCreationsErrorBody]:
        """Returns a paginated list of metadata model creation requests for a migration project, initiated by
        StartMetadataModelCreation. To cancel a queued or in-progress request, call CancelMetadataModelCreation.
        Required permissions: dms:DescribeMetadataModelCreations. For more information, see Actions, resources, and
        condition keys for Database Migration Service.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeMetadataModelCreations"),
            headers=[
                param[XAmzTargetDescribeMetadataModelCreationsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_metadata_model_creations_error_mapper,
            request_options=request_options,
        )

    async def start_metadata_model_creation(
        self,
        x_amz_target: XAmzTargetStartMetadataModelCreationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, StartMetadataModelCreationErrorBody]:
        """Queues the creation of a metadata model in the source metadata tree. If other requests created by Start*
        operations are already in the migration project's queue, the creation begins after they complete. This operation
        supports only Microsoft SQL Server to Aurora PostgreSQL and Microsoft SQL Server to Amazon RDS for PostgreSQL
        conversion paths. To check the status of the creation request, call DescribeMetadataModelCreations using the
        returned RequestIdentifier as a filter. To cancel a queued or in-progress request, call
        CancelMetadataModelCreation with the returned RequestIdentifier. Calling StartMetadataModelImport with Refresh
        deletes metadata models created by this operation. After the creation completes successfully: To evaluate
        conversion complexity, call StartMetadataModelAssessment. To convert to the target database format, call
        StartMetadataModelConversion. Required permissions: dms:StartMetadataModelCreation. For more information, see
        Actions, resources, and condition keys for Database Migration Service.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#StartMetadataModelCreation"),
            headers=[
                param[XAmzTargetStartMetadataModelCreationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=start_metadata_model_creation_error_mapper,
            request_options=request_options,
        )
