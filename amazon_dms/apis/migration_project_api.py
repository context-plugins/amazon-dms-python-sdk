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
from ..errors.create_migration_project_error import (
    CreateMigrationProjectErrorBody,
    create_migration_project_error_mapper,
)
from ..errors.delete_migration_project_error import (
    DeleteMigrationProjectErrorBody,
    delete_migration_project_error_mapper,
)
from ..errors.describe_migration_projects_error import (
    DescribeMigrationProjectsErrorBody,
    describe_migration_projects_error_mapper,
)
from ..errors.modify_migration_project_error import (
    ModifyMigrationProjectErrorBody,
    modify_migration_project_error_mapper,
)
from ..models.enums.x_amz_target_aws_database_migration_service_migration_project_api import (
    XAmzTargetAwsDatabaseMigrationServiceMigrationProjectApiOrStr,
)
from ..models.enums.x_amz_target_delete_migration_project import XAmzTargetDeleteMigrationProjectOrStr
from ..models.enums.x_amz_target_describe_migration_projects import XAmzTargetDescribeMigrationProjectsOrStr
from ..models.enums.x_amz_target_modify_migration_project import XAmzTargetModifyMigrationProjectOrStr
from ..server.server import Server


class MigrationProjectApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = MigrationProjectApiWithRawResponse(client, server, auth)

    def create_migration_project(
        self,
        x_amz_target: XAmzTargetAwsDatabaseMigrationServiceMigrationProjectApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates the migration project using the specified parameters. You can run this action only after you create
        an instance profile and data providers using CreateInstanceProfile and CreateDataProvider. Required permissions:
        dms:CreateMigrationProject. For more information, see Actions, resources, and condition keys for Database
        Migration Service.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedFault; FailedDependencyFault; ResourceAlreadyExistsFault; ResourceNotFoundFault;
                ResourceQuotaExceededFault; S3AccessDeniedFault; S3ResourceNotFoundFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_migration_project(x_amz_target, request_options=request_options))

    def delete_migration_project(
        self,
        x_amz_target: XAmzTargetDeleteMigrationProjectOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified migration project. Required permissions: dms:DeleteMigrationProject. For more
        information, see Actions, resources, and condition keys for Database Migration Service. The migration project
        must be closed before you can delete it.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedFault; FailedDependencyFault; InvalidResourceStateFault; ResourceNotFoundFault
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_migration_project(x_amz_target, request_options=request_options))

    def describe_migration_projects(
        self,
        x_amz_target: XAmzTargetDescribeMigrationProjectsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a paginated list of migration projects for your account in the current region. Required permissions:
        dms:ListMigrationProjects. For more information, see Actions, resources, and condition keys for Database
        Migration Service.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedFault; FailedDependencyFault; ResourceNotFoundFault ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_migration_projects(x_amz_target, request_options=request_options)
        )

    def modify_migration_project(
        self,
        x_amz_target: XAmzTargetModifyMigrationProjectOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies the specified migration project using the provided parameters. Required permissions:
        dms:UpdateMigrationProject. For more information, see Actions, resources, and condition keys for Database
        Migration Service. The migration project must be closed before you can modify it.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedFault; FailedDependencyFault; InvalidResourceStateFault; ResourceNotFoundFault;
                S3AccessDeniedFault; S3ResourceNotFoundFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.modify_migration_project(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> MigrationProjectApiWithRawResponse:
        return self._with_raw_response


class AsyncMigrationProjectApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncMigrationProjectApiWithRawResponse(client, server, auth)

    async def create_migration_project(
        self,
        x_amz_target: XAmzTargetAwsDatabaseMigrationServiceMigrationProjectApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates the migration project using the specified parameters. You can run this action only after you create
        an instance profile and data providers using CreateInstanceProfile and CreateDataProvider. Required permissions:
        dms:CreateMigrationProject. For more information, see Actions, resources, and condition keys for Database
        Migration Service.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedFault; FailedDependencyFault; ResourceAlreadyExistsFault; ResourceNotFoundFault;
                ResourceQuotaExceededFault; S3AccessDeniedFault; S3ResourceNotFoundFault ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.create_migration_project(x_amz_target, request_options=request_options)
        )

    async def delete_migration_project(
        self,
        x_amz_target: XAmzTargetDeleteMigrationProjectOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified migration project. Required permissions: dms:DeleteMigrationProject. For more
        information, see Actions, resources, and condition keys for Database Migration Service. The migration project
        must be closed before you can delete it.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedFault; FailedDependencyFault; InvalidResourceStateFault; ResourceNotFoundFault
                ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_migration_project(x_amz_target, request_options=request_options)
        )

    async def describe_migration_projects(
        self,
        x_amz_target: XAmzTargetDescribeMigrationProjectsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a paginated list of migration projects for your account in the current region. Required permissions:
        dms:ListMigrationProjects. For more information, see Actions, resources, and condition keys for Database
        Migration Service.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedFault; FailedDependencyFault; ResourceNotFoundFault ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_migration_projects(x_amz_target, request_options=request_options)
        )

    async def modify_migration_project(
        self,
        x_amz_target: XAmzTargetModifyMigrationProjectOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies the specified migration project using the provided parameters. Required permissions:
        dms:UpdateMigrationProject. For more information, see Actions, resources, and condition keys for Database
        Migration Service. The migration project must be closed before you can modify it.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedFault; FailedDependencyFault; InvalidResourceStateFault; ResourceNotFoundFault;
                S3AccessDeniedFault; S3ResourceNotFoundFault ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.modify_migration_project(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncMigrationProjectApiWithRawResponse:
        return self._with_raw_response


class MigrationProjectApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_migration_project(
        self,
        x_amz_target: XAmzTargetAwsDatabaseMigrationServiceMigrationProjectApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateMigrationProjectErrorBody]:
        """Creates the migration project using the specified parameters. You can run this action only after you create
        an instance profile and data providers using CreateInstanceProfile and CreateDataProvider. Required permissions:
        dms:CreateMigrationProject. For more information, see Actions, resources, and condition keys for Database
        Migration Service.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateMigrationProject"),
            headers=[
                param[XAmzTargetAwsDatabaseMigrationServiceMigrationProjectApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_migration_project_error_mapper,
            request_options=request_options,
        )

    def delete_migration_project(
        self,
        x_amz_target: XAmzTargetDeleteMigrationProjectOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteMigrationProjectErrorBody]:
        """Deletes the specified migration project. Required permissions: dms:DeleteMigrationProject. For more
        information, see Actions, resources, and condition keys for Database Migration Service. The migration project
        must be closed before you can delete it.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteMigrationProject"),
            headers=[
                param[XAmzTargetDeleteMigrationProjectOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_migration_project_error_mapper,
            request_options=request_options,
        )

    def describe_migration_projects(
        self,
        x_amz_target: XAmzTargetDescribeMigrationProjectsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeMigrationProjectsErrorBody]:
        """Returns a paginated list of migration projects for your account in the current region. Required permissions:
        dms:ListMigrationProjects. For more information, see Actions, resources, and condition keys for Database
        Migration Service.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeMigrationProjects"),
            headers=[
                param[XAmzTargetDescribeMigrationProjectsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_migration_projects_error_mapper,
            request_options=request_options,
        )

    def modify_migration_project(
        self,
        x_amz_target: XAmzTargetModifyMigrationProjectOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ModifyMigrationProjectErrorBody]:
        """Modifies the specified migration project using the provided parameters. Required permissions:
        dms:UpdateMigrationProject. For more information, see Actions, resources, and condition keys for Database
        Migration Service. The migration project must be closed before you can modify it.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ModifyMigrationProject"),
            headers=[
                param[XAmzTargetModifyMigrationProjectOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=modify_migration_project_error_mapper,
            request_options=request_options,
        )


class AsyncMigrationProjectApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_migration_project(
        self,
        x_amz_target: XAmzTargetAwsDatabaseMigrationServiceMigrationProjectApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateMigrationProjectErrorBody]:
        """Creates the migration project using the specified parameters. You can run this action only after you create
        an instance profile and data providers using CreateInstanceProfile and CreateDataProvider. Required permissions:
        dms:CreateMigrationProject. For more information, see Actions, resources, and condition keys for Database
        Migration Service.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateMigrationProject"),
            headers=[
                param[XAmzTargetAwsDatabaseMigrationServiceMigrationProjectApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_migration_project_error_mapper,
            request_options=request_options,
        )

    async def delete_migration_project(
        self,
        x_amz_target: XAmzTargetDeleteMigrationProjectOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteMigrationProjectErrorBody]:
        """Deletes the specified migration project. Required permissions: dms:DeleteMigrationProject. For more
        information, see Actions, resources, and condition keys for Database Migration Service. The migration project
        must be closed before you can delete it.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteMigrationProject"),
            headers=[
                param[XAmzTargetDeleteMigrationProjectOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_migration_project_error_mapper,
            request_options=request_options,
        )

    async def describe_migration_projects(
        self,
        x_amz_target: XAmzTargetDescribeMigrationProjectsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeMigrationProjectsErrorBody]:
        """Returns a paginated list of migration projects for your account in the current region. Required permissions:
        dms:ListMigrationProjects. For more information, see Actions, resources, and condition keys for Database
        Migration Service.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeMigrationProjects"),
            headers=[
                param[XAmzTargetDescribeMigrationProjectsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_migration_projects_error_mapper,
            request_options=request_options,
        )

    async def modify_migration_project(
        self,
        x_amz_target: XAmzTargetModifyMigrationProjectOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ModifyMigrationProjectErrorBody]:
        """Modifies the specified migration project using the provided parameters. Required permissions:
        dms:UpdateMigrationProject. For more information, see Actions, resources, and condition keys for Database
        Migration Service. The migration project must be closed before you can modify it.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ModifyMigrationProject"),
            headers=[
                param[XAmzTargetModifyMigrationProjectOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=modify_migration_project_error_mapper,
            request_options=request_options,
        )
