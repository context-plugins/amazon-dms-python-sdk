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
from ..errors.describe_metadata_model_assessments_error import (
    DescribeMetadataModelAssessmentsErrorBody,
    describe_metadata_model_assessments_error_mapper,
)
from ..errors.export_metadata_model_assessment_error import (
    ExportMetadataModelAssessmentErrorBody,
    export_metadata_model_assessment_error_mapper,
)
from ..errors.start_metadata_model_assessment_error import (
    StartMetadataModelAssessmentErrorBody,
    start_metadata_model_assessment_error_mapper,
)
from ..models.enums.x_amz_target_aws_database_migration_service_metadata_model_assessment_api import (
    XAmzTargetAwsDatabaseMigrationServiceMetadataModelAssessmentApiOrStr,
)
from ..models.enums.x_amz_target_export_metadata_model_assessment import XAmzTargetExportMetadataModelAssessmentOrStr
from ..models.enums.x_amz_target_start_metadata_model_assessment import XAmzTargetStartMetadataModelAssessmentOrStr
from ..server.server import Server


class MetadataModelAssessment:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = MetadataModelAssessmentWithRawResponse(client, server, auth)

    def describe_metadata_model_assessments(
        self,
        x_amz_target: XAmzTargetAwsDatabaseMigrationServiceMetadataModelAssessmentApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a paginated list of metadata model assessment requests for a migration project, initiated by
        StartMetadataModelAssessment. Required permissions: dms:ListMetadataModelAssessments. For more information, see
        Actions, resources, and condition keys for Database Migration Service.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundFault ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_metadata_model_assessments(x_amz_target, request_options=request_options)
        )

    def export_metadata_model_assessment(
        self,
        x_amz_target: XAmzTargetExportMetadataModelAssessmentOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Saves a copy of a database migration assessment report to your Amazon S3 bucket. DMS can save your assessment
        report as a comma-separated value (CSV) or a PDF file. Required permissions: dms:ExportMetadataModelAssessment.
        For more information, see Actions, resources, and condition keys for Database Migration Service.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundFault ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.export_metadata_model_assessment(x_amz_target, request_options=request_options)
        )

    def start_metadata_model_assessment(
        self,
        x_amz_target: XAmzTargetStartMetadataModelAssessmentOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Queues an assessment of the selected source metadata models (database objects such as tables, views, and
        procedures) to evaluate conversion complexity to the target database format. If other requests created by Start*
        operations are already in the migration project's queue, the assessment begins after they complete. The
        assessment request loads metadata models that are not yet in the metadata tree, but does not reload metadata
        models that are already present. If your source database has changed since the metadata was loaded, refresh the
        affected metadata models with StartMetadataModelImport before calling this operation. To check the status of the
        assessment request, call DescribeMetadataModelAssessments using the returned RequestIdentifier as a filter. To
        export the conversion assessment report after the request completes successfully, call
        ExportMetadataModelAssessment. Required permissions: dms:StartMetadataModelAssessment. For more information, see
        Actions, resources, and condition keys for Database Migration Service.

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
            self._with_raw_response.start_metadata_model_assessment(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> MetadataModelAssessmentWithRawResponse:
        return self._with_raw_response


class AsyncMetadataModelAssessment:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncMetadataModelAssessmentWithRawResponse(client, server, auth)

    async def describe_metadata_model_assessments(
        self,
        x_amz_target: XAmzTargetAwsDatabaseMigrationServiceMetadataModelAssessmentApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a paginated list of metadata model assessment requests for a migration project, initiated by
        StartMetadataModelAssessment. Required permissions: dms:ListMetadataModelAssessments. For more information, see
        Actions, resources, and condition keys for Database Migration Service.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundFault ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_metadata_model_assessments(
                x_amz_target, request_options=request_options
            ),
        )

    async def export_metadata_model_assessment(
        self,
        x_amz_target: XAmzTargetExportMetadataModelAssessmentOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Saves a copy of a database migration assessment report to your Amazon S3 bucket. DMS can save your assessment
        report as a comma-separated value (CSV) or a PDF file. Required permissions: dms:ExportMetadataModelAssessment.
        For more information, see Actions, resources, and condition keys for Database Migration Service.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundFault ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.export_metadata_model_assessment(
                x_amz_target, request_options=request_options
            ),
        )

    async def start_metadata_model_assessment(
        self,
        x_amz_target: XAmzTargetStartMetadataModelAssessmentOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Queues an assessment of the selected source metadata models (database objects such as tables, views, and
        procedures) to evaluate conversion complexity to the target database format. If other requests created by Start*
        operations are already in the migration project's queue, the assessment begins after they complete. The
        assessment request loads metadata models that are not yet in the metadata tree, but does not reload metadata
        models that are already present. If your source database has changed since the metadata was loaded, refresh the
        affected metadata models with StartMetadataModelImport before calling this operation. To check the status of the
        assessment request, call DescribeMetadataModelAssessments using the returned RequestIdentifier as a filter. To
        export the conversion assessment report after the request completes successfully, call
        ExportMetadataModelAssessment. Required permissions: dms:StartMetadataModelAssessment. For more information, see
        Actions, resources, and condition keys for Database Migration Service.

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
            await self._with_raw_response.start_metadata_model_assessment(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncMetadataModelAssessmentWithRawResponse:
        return self._with_raw_response


class MetadataModelAssessmentWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def describe_metadata_model_assessments(
        self,
        x_amz_target: XAmzTargetAwsDatabaseMigrationServiceMetadataModelAssessmentApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeMetadataModelAssessmentsErrorBody]:
        """Returns a paginated list of metadata model assessment requests for a migration project, initiated by
        StartMetadataModelAssessment. Required permissions: dms:ListMetadataModelAssessments. For more information, see
        Actions, resources, and condition keys for Database Migration Service.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeMetadataModelAssessments"),
            headers=[
                param[XAmzTargetAwsDatabaseMigrationServiceMetadataModelAssessmentApiOrStr](
                    "X-Amz-Target", x_amz_target
                ),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_metadata_model_assessments_error_mapper,
            request_options=request_options,
        )

    def export_metadata_model_assessment(
        self,
        x_amz_target: XAmzTargetExportMetadataModelAssessmentOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ExportMetadataModelAssessmentErrorBody]:
        """Saves a copy of a database migration assessment report to your Amazon S3 bucket. DMS can save your assessment
        report as a comma-separated value (CSV) or a PDF file. Required permissions: dms:ExportMetadataModelAssessment.
        For more information, see Actions, resources, and condition keys for Database Migration Service.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ExportMetadataModelAssessment"),
            headers=[
                param[XAmzTargetExportMetadataModelAssessmentOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=export_metadata_model_assessment_error_mapper,
            request_options=request_options,
        )

    def start_metadata_model_assessment(
        self,
        x_amz_target: XAmzTargetStartMetadataModelAssessmentOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, StartMetadataModelAssessmentErrorBody]:
        """Queues an assessment of the selected source metadata models (database objects such as tables, views, and
        procedures) to evaluate conversion complexity to the target database format. If other requests created by Start*
        operations are already in the migration project's queue, the assessment begins after they complete. The
        assessment request loads metadata models that are not yet in the metadata tree, but does not reload metadata
        models that are already present. If your source database has changed since the metadata was loaded, refresh the
        affected metadata models with StartMetadataModelImport before calling this operation. To check the status of the
        assessment request, call DescribeMetadataModelAssessments using the returned RequestIdentifier as a filter. To
        export the conversion assessment report after the request completes successfully, call
        ExportMetadataModelAssessment. Required permissions: dms:StartMetadataModelAssessment. For more information, see
        Actions, resources, and condition keys for Database Migration Service.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#StartMetadataModelAssessment"),
            headers=[
                param[XAmzTargetStartMetadataModelAssessmentOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=start_metadata_model_assessment_error_mapper,
            request_options=request_options,
        )


class AsyncMetadataModelAssessmentWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def describe_metadata_model_assessments(
        self,
        x_amz_target: XAmzTargetAwsDatabaseMigrationServiceMetadataModelAssessmentApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeMetadataModelAssessmentsErrorBody]:
        """Returns a paginated list of metadata model assessment requests for a migration project, initiated by
        StartMetadataModelAssessment. Required permissions: dms:ListMetadataModelAssessments. For more information, see
        Actions, resources, and condition keys for Database Migration Service.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeMetadataModelAssessments"),
            headers=[
                param[XAmzTargetAwsDatabaseMigrationServiceMetadataModelAssessmentApiOrStr](
                    "X-Amz-Target", x_amz_target
                ),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_metadata_model_assessments_error_mapper,
            request_options=request_options,
        )

    async def export_metadata_model_assessment(
        self,
        x_amz_target: XAmzTargetExportMetadataModelAssessmentOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ExportMetadataModelAssessmentErrorBody]:
        """Saves a copy of a database migration assessment report to your Amazon S3 bucket. DMS can save your assessment
        report as a comma-separated value (CSV) or a PDF file. Required permissions: dms:ExportMetadataModelAssessment.
        For more information, see Actions, resources, and condition keys for Database Migration Service.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ExportMetadataModelAssessment"),
            headers=[
                param[XAmzTargetExportMetadataModelAssessmentOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=export_metadata_model_assessment_error_mapper,
            request_options=request_options,
        )

    async def start_metadata_model_assessment(
        self,
        x_amz_target: XAmzTargetStartMetadataModelAssessmentOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, StartMetadataModelAssessmentErrorBody]:
        """Queues an assessment of the selected source metadata models (database objects such as tables, views, and
        procedures) to evaluate conversion complexity to the target database format. If other requests created by Start*
        operations are already in the migration project's queue, the assessment begins after they complete. The
        assessment request loads metadata models that are not yet in the metadata tree, but does not reload metadata
        models that are already present. If your source database has changed since the metadata was loaded, refresh the
        affected metadata models with StartMetadataModelImport before calling this operation. To check the status of the
        assessment request, call DescribeMetadataModelAssessments using the returned RequestIdentifier as a filter. To
        export the conversion assessment report after the request completes successfully, call
        ExportMetadataModelAssessment. Required permissions: dms:StartMetadataModelAssessment. For more information, see
        Actions, resources, and condition keys for Database Migration Service.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#StartMetadataModelAssessment"),
            headers=[
                param[XAmzTargetStartMetadataModelAssessmentOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=start_metadata_model_assessment_error_mapper,
            request_options=request_options,
        )
