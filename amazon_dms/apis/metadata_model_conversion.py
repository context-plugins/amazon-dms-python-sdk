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
from ..errors.cancel_metadata_model_conversion_error import (
    CancelMetadataModelConversionErrorBody,
    cancel_metadata_model_conversion_error_mapper,
)
from ..errors.describe_metadata_model_conversions_error import (
    DescribeMetadataModelConversionsErrorBody,
    describe_metadata_model_conversions_error_mapper,
)
from ..errors.start_metadata_model_conversion_error import (
    StartMetadataModelConversionErrorBody,
    start_metadata_model_conversion_error_mapper,
)
from ..models.enums.x_amz_target_aws_database_migration_service_metadata_model_conversion_api import (
    XAmzTargetAwsDatabaseMigrationServiceMetadataModelConversionApiOrStr,
)
from ..models.enums.x_amz_target_describe_metadata_model_conversions import (
    XAmzTargetDescribeMetadataModelConversionsOrStr,
)
from ..models.enums.x_amz_target_start_metadata_model_conversion import XAmzTargetStartMetadataModelConversionOrStr
from ..server.server import Server


class MetadataModelConversion:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = MetadataModelConversionWithRawResponse(client, server, auth)

    def cancel_metadata_model_conversion(
        self,
        x_amz_target: XAmzTargetAwsDatabaseMigrationServiceMetadataModelConversionApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Cancels a single metadata model conversion operation that was started with StartMetadataModelConversion.
        Required permissions: dms:CancelMetadataModelConversion. For more information, see Actions, resources, and
        condition keys for Database Migration Service.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedFault; InvalidResourceStateFault; ResourceNotFoundFault ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.cancel_metadata_model_conversion(x_amz_target, request_options=request_options)
        )

    def describe_metadata_model_conversions(
        self,
        x_amz_target: XAmzTargetDescribeMetadataModelConversionsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a paginated list of metadata model conversion requests for a migration project, initiated by
        StartMetadataModelConversion. To cancel a queued or in-progress request, call CancelMetadataModelConversion.
        Required permissions: dms:ListMetadataModelConversions. For more information, see Actions, resources, and
        condition keys for Database Migration Service.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundFault ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_metadata_model_conversions(x_amz_target, request_options=request_options)
        )

    def start_metadata_model_conversion(
        self,
        x_amz_target: XAmzTargetStartMetadataModelConversionOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Queues a conversion of the selected source metadata models (database objects such as tables, views, and
        procedures) to the target database format. If other requests created by Start* operations are already in the
        migration project's queue, the conversion begins after they complete. The conversion request loads metadata
        models that are not yet in the metadata tree, but does not reload metadata models that are already present. If
        your source database has changed since the metadata was loaded, refresh the affected metadata models with
        StartMetadataModelImport before calling this operation. If converted objects already exist in the target
        metadata tree, the conversion overwrites them, including any manual edits. To check the status of the conversion
        request, call DescribeMetadataModelConversions using the returned RequestIdentifier as a filter. To cancel a
        queued or in-progress request, call CancelMetadataModelConversion with the returned RequestIdentifier. After the
        conversion completes successfully: To export a post-conversion assessment report, call
        ExportMetadataModelAssessment. To retrieve converted code, use any of the following options:
        DescribeMetadataModel and DescribeMetadata

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedFault; InvalidResourceStateFault; KMSKeyNotAccessibleFault;
                ResourceAlreadyExistsFault; ResourceNotFoundFault; ResourceQuotaExceededFault; S3AccessDeniedFault;
                S3ResourceNotFoundFault ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.start_metadata_model_conversion(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> MetadataModelConversionWithRawResponse:
        return self._with_raw_response


class AsyncMetadataModelConversion:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncMetadataModelConversionWithRawResponse(client, server, auth)

    async def cancel_metadata_model_conversion(
        self,
        x_amz_target: XAmzTargetAwsDatabaseMigrationServiceMetadataModelConversionApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Cancels a single metadata model conversion operation that was started with StartMetadataModelConversion.
        Required permissions: dms:CancelMetadataModelConversion. For more information, see Actions, resources, and
        condition keys for Database Migration Service.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedFault; InvalidResourceStateFault; ResourceNotFoundFault ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.cancel_metadata_model_conversion(
                x_amz_target, request_options=request_options
            ),
        )

    async def describe_metadata_model_conversions(
        self,
        x_amz_target: XAmzTargetDescribeMetadataModelConversionsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a paginated list of metadata model conversion requests for a migration project, initiated by
        StartMetadataModelConversion. To cancel a queued or in-progress request, call CancelMetadataModelConversion.
        Required permissions: dms:ListMetadataModelConversions. For more information, see Actions, resources, and
        condition keys for Database Migration Service.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundFault ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_metadata_model_conversions(
                x_amz_target, request_options=request_options
            ),
        )

    async def start_metadata_model_conversion(
        self,
        x_amz_target: XAmzTargetStartMetadataModelConversionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Queues a conversion of the selected source metadata models (database objects such as tables, views, and
        procedures) to the target database format. If other requests created by Start* operations are already in the
        migration project's queue, the conversion begins after they complete. The conversion request loads metadata
        models that are not yet in the metadata tree, but does not reload metadata models that are already present. If
        your source database has changed since the metadata was loaded, refresh the affected metadata models with
        StartMetadataModelImport before calling this operation. If converted objects already exist in the target
        metadata tree, the conversion overwrites them, including any manual edits. To check the status of the conversion
        request, call DescribeMetadataModelConversions using the returned RequestIdentifier as a filter. To cancel a
        queued or in-progress request, call CancelMetadataModelConversion with the returned RequestIdentifier. After the
        conversion completes successfully: To export a post-conversion assessment report, call
        ExportMetadataModelAssessment. To retrieve converted code, use any of the following options:
        DescribeMetadataModel and DescribeMetadata

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedFault; InvalidResourceStateFault; KMSKeyNotAccessibleFault;
                ResourceAlreadyExistsFault; ResourceNotFoundFault; ResourceQuotaExceededFault; S3AccessDeniedFault;
                S3ResourceNotFoundFault ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.start_metadata_model_conversion(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncMetadataModelConversionWithRawResponse:
        return self._with_raw_response


class MetadataModelConversionWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def cancel_metadata_model_conversion(
        self,
        x_amz_target: XAmzTargetAwsDatabaseMigrationServiceMetadataModelConversionApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CancelMetadataModelConversionErrorBody]:
        """Cancels a single metadata model conversion operation that was started with StartMetadataModelConversion.
        Required permissions: dms:CancelMetadataModelConversion. For more information, see Actions, resources, and
        condition keys for Database Migration Service.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CancelMetadataModelConversion"),
            headers=[
                param[XAmzTargetAwsDatabaseMigrationServiceMetadataModelConversionApiOrStr](
                    "X-Amz-Target", x_amz_target
                ),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=cancel_metadata_model_conversion_error_mapper,
            request_options=request_options,
        )

    def describe_metadata_model_conversions(
        self,
        x_amz_target: XAmzTargetDescribeMetadataModelConversionsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeMetadataModelConversionsErrorBody]:
        """Returns a paginated list of metadata model conversion requests for a migration project, initiated by
        StartMetadataModelConversion. To cancel a queued or in-progress request, call CancelMetadataModelConversion.
        Required permissions: dms:ListMetadataModelConversions. For more information, see Actions, resources, and
        condition keys for Database Migration Service.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeMetadataModelConversions"),
            headers=[
                param[XAmzTargetDescribeMetadataModelConversionsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_metadata_model_conversions_error_mapper,
            request_options=request_options,
        )

    def start_metadata_model_conversion(
        self,
        x_amz_target: XAmzTargetStartMetadataModelConversionOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, StartMetadataModelConversionErrorBody]:
        """Queues a conversion of the selected source metadata models (database objects such as tables, views, and
        procedures) to the target database format. If other requests created by Start* operations are already in the
        migration project's queue, the conversion begins after they complete. The conversion request loads metadata
        models that are not yet in the metadata tree, but does not reload metadata models that are already present. If
        your source database has changed since the metadata was loaded, refresh the affected metadata models with
        StartMetadataModelImport before calling this operation. If converted objects already exist in the target
        metadata tree, the conversion overwrites them, including any manual edits. To check the status of the conversion
        request, call DescribeMetadataModelConversions using the returned RequestIdentifier as a filter. To cancel a
        queued or in-progress request, call CancelMetadataModelConversion with the returned RequestIdentifier. After the
        conversion completes successfully: To export a post-conversion assessment report, call
        ExportMetadataModelAssessment. To retrieve converted code, use any of the following options:
        DescribeMetadataModel and DescribeMetadata

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#StartMetadataModelConversion"),
            headers=[
                param[XAmzTargetStartMetadataModelConversionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=start_metadata_model_conversion_error_mapper,
            request_options=request_options,
        )


class AsyncMetadataModelConversionWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def cancel_metadata_model_conversion(
        self,
        x_amz_target: XAmzTargetAwsDatabaseMigrationServiceMetadataModelConversionApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CancelMetadataModelConversionErrorBody]:
        """Cancels a single metadata model conversion operation that was started with StartMetadataModelConversion.
        Required permissions: dms:CancelMetadataModelConversion. For more information, see Actions, resources, and
        condition keys for Database Migration Service.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CancelMetadataModelConversion"),
            headers=[
                param[XAmzTargetAwsDatabaseMigrationServiceMetadataModelConversionApiOrStr](
                    "X-Amz-Target", x_amz_target
                ),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=cancel_metadata_model_conversion_error_mapper,
            request_options=request_options,
        )

    async def describe_metadata_model_conversions(
        self,
        x_amz_target: XAmzTargetDescribeMetadataModelConversionsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeMetadataModelConversionsErrorBody]:
        """Returns a paginated list of metadata model conversion requests for a migration project, initiated by
        StartMetadataModelConversion. To cancel a queued or in-progress request, call CancelMetadataModelConversion.
        Required permissions: dms:ListMetadataModelConversions. For more information, see Actions, resources, and
        condition keys for Database Migration Service.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeMetadataModelConversions"),
            headers=[
                param[XAmzTargetDescribeMetadataModelConversionsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_metadata_model_conversions_error_mapper,
            request_options=request_options,
        )

    async def start_metadata_model_conversion(
        self,
        x_amz_target: XAmzTargetStartMetadataModelConversionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, StartMetadataModelConversionErrorBody]:
        """Queues a conversion of the selected source metadata models (database objects such as tables, views, and
        procedures) to the target database format. If other requests created by Start* operations are already in the
        migration project's queue, the conversion begins after they complete. The conversion request loads metadata
        models that are not yet in the metadata tree, but does not reload metadata models that are already present. If
        your source database has changed since the metadata was loaded, refresh the affected metadata models with
        StartMetadataModelImport before calling this operation. If converted objects already exist in the target
        metadata tree, the conversion overwrites them, including any manual edits. To check the status of the conversion
        request, call DescribeMetadataModelConversions using the returned RequestIdentifier as a filter. To cancel a
        queued or in-progress request, call CancelMetadataModelConversion with the returned RequestIdentifier. After the
        conversion completes successfully: To export a post-conversion assessment report, call
        ExportMetadataModelAssessment. To retrieve converted code, use any of the following options:
        DescribeMetadataModel and DescribeMetadata

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#StartMetadataModelConversion"),
            headers=[
                param[XAmzTargetStartMetadataModelConversionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=start_metadata_model_conversion_error_mapper,
            request_options=request_options,
        )
