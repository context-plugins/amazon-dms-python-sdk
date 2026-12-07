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
from ..errors.create_instance_profile_error import CreateInstanceProfileErrorBody, create_instance_profile_error_mapper
from ..errors.delete_instance_profile_error import DeleteInstanceProfileErrorBody, delete_instance_profile_error_mapper
from ..errors.describe_instance_profiles_error import (
    DescribeInstanceProfilesErrorBody,
    describe_instance_profiles_error_mapper,
)
from ..errors.modify_instance_profile_error import ModifyInstanceProfileErrorBody, modify_instance_profile_error_mapper
from ..models.enums.x_amz_target_aws_database_migration_service_instance_profile_api import (
    XAmzTargetAwsDatabaseMigrationServiceInstanceProfileApiOrStr,
)
from ..models.enums.x_amz_target_delete_instance_profile import XAmzTargetDeleteInstanceProfileOrStr
from ..models.enums.x_amz_target_describe_instance_profiles import XAmzTargetDescribeInstanceProfilesOrStr
from ..models.enums.x_amz_target_modify_instance_profile import XAmzTargetModifyInstanceProfileOrStr
from ..server.server import Server


class InstanceProfileApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = InstanceProfileApiWithRawResponse(client, server, auth)

    def create_instance_profile(
        self,
        x_amz_target: XAmzTargetAwsDatabaseMigrationServiceInstanceProfileApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates the instance profile using the specified parameters. Required permissions: dms:CreateInstanceProfile.
        For more information, see Actions, resources, and condition keys for Database Migration Service.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedFault; FailedDependencyFault; InvalidResourceStateFault; KMSKeyNotAccessibleFault;
                ResourceAlreadyExistsFault; ResourceNotFoundFault; ResourceQuotaExceededFault; S3AccessDeniedFault;
                S3ResourceNotFoundFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_instance_profile(x_amz_target, request_options=request_options))

    def delete_instance_profile(
        self, x_amz_target: XAmzTargetDeleteInstanceProfileOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes the specified instance profile. Required permissions: dms:DeleteInstanceProfile. For more
        information, see Actions, resources, and condition keys for Database Migration Service. All migration projects
        associated with the instance profile must be deleted or modified before you can delete the instance profile.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedFault; FailedDependencyFault; InvalidResourceStateFault; ResourceNotFoundFault
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_instance_profile(x_amz_target, request_options=request_options))

    def describe_instance_profiles(
        self,
        x_amz_target: XAmzTargetDescribeInstanceProfilesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a paginated list of instance profiles for your account in the current region. Required permissions:
        dms:ListInstanceProfiles. For more information, see Actions, resources, and condition keys for Database
        Migration Service.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedFault; FailedDependencyFault; ResourceNotFoundFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_instance_profiles(x_amz_target, request_options=request_options))

    def modify_instance_profile(
        self, x_amz_target: XAmzTargetModifyInstanceProfileOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Modifies the specified instance profile using the provided parameters. Required permissions:
        dms:UpdateInstanceProfile. For more information, see Actions, resources, and condition keys for Database
        Migration Service. All migration projects associated with the instance profile must be deleted or modified
        before you can modify the instance profile.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedFault; FailedDependencyFault; InvalidResourceStateFault; KMSKeyNotAccessibleFault;
                ResourceNotFoundFault; S3AccessDeniedFault; S3ResourceNotFoundFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.modify_instance_profile(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> InstanceProfileApiWithRawResponse:
        return self._with_raw_response


class AsyncInstanceProfileApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncInstanceProfileApiWithRawResponse(client, server, auth)

    async def create_instance_profile(
        self,
        x_amz_target: XAmzTargetAwsDatabaseMigrationServiceInstanceProfileApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates the instance profile using the specified parameters. Required permissions: dms:CreateInstanceProfile.
        For more information, see Actions, resources, and condition keys for Database Migration Service.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedFault; FailedDependencyFault; InvalidResourceStateFault; KMSKeyNotAccessibleFault;
                ResourceAlreadyExistsFault; ResourceNotFoundFault; ResourceQuotaExceededFault; S3AccessDeniedFault;
                S3ResourceNotFoundFault ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.create_instance_profile(x_amz_target, request_options=request_options)
        )

    async def delete_instance_profile(
        self,
        x_amz_target: XAmzTargetDeleteInstanceProfileOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified instance profile. Required permissions: dms:DeleteInstanceProfile. For more
        information, see Actions, resources, and condition keys for Database Migration Service. All migration projects
        associated with the instance profile must be deleted or modified before you can delete the instance profile.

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
            await self._with_raw_response.delete_instance_profile(x_amz_target, request_options=request_options)
        )

    async def describe_instance_profiles(
        self,
        x_amz_target: XAmzTargetDescribeInstanceProfilesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a paginated list of instance profiles for your account in the current region. Required permissions:
        dms:ListInstanceProfiles. For more information, see Actions, resources, and condition keys for Database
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
            await self._with_raw_response.describe_instance_profiles(x_amz_target, request_options=request_options)
        )

    async def modify_instance_profile(
        self,
        x_amz_target: XAmzTargetModifyInstanceProfileOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies the specified instance profile using the provided parameters. Required permissions:
        dms:UpdateInstanceProfile. For more information, see Actions, resources, and condition keys for Database
        Migration Service. All migration projects associated with the instance profile must be deleted or modified
        before you can modify the instance profile.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedFault; FailedDependencyFault; InvalidResourceStateFault; KMSKeyNotAccessibleFault;
                ResourceNotFoundFault; S3AccessDeniedFault; S3ResourceNotFoundFault ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.modify_instance_profile(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncInstanceProfileApiWithRawResponse:
        return self._with_raw_response


class InstanceProfileApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_instance_profile(
        self,
        x_amz_target: XAmzTargetAwsDatabaseMigrationServiceInstanceProfileApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateInstanceProfileErrorBody]:
        """Creates the instance profile using the specified parameters. Required permissions: dms:CreateInstanceProfile.
        For more information, see Actions, resources, and condition keys for Database Migration Service.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateInstanceProfile"),
            headers=[
                param[XAmzTargetAwsDatabaseMigrationServiceInstanceProfileApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_instance_profile_error_mapper,
            request_options=request_options,
        )

    def delete_instance_profile(
        self, x_amz_target: XAmzTargetDeleteInstanceProfileOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteInstanceProfileErrorBody]:
        """Deletes the specified instance profile. Required permissions: dms:DeleteInstanceProfile. For more
        information, see Actions, resources, and condition keys for Database Migration Service. All migration projects
        associated with the instance profile must be deleted or modified before you can delete the instance profile.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteInstanceProfile"),
            headers=[
                param[XAmzTargetDeleteInstanceProfileOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_instance_profile_error_mapper,
            request_options=request_options,
        )

    def describe_instance_profiles(
        self,
        x_amz_target: XAmzTargetDescribeInstanceProfilesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeInstanceProfilesErrorBody]:
        """Returns a paginated list of instance profiles for your account in the current region. Required permissions:
        dms:ListInstanceProfiles. For more information, see Actions, resources, and condition keys for Database
        Migration Service.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeInstanceProfiles"),
            headers=[
                param[XAmzTargetDescribeInstanceProfilesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_instance_profiles_error_mapper,
            request_options=request_options,
        )

    def modify_instance_profile(
        self, x_amz_target: XAmzTargetModifyInstanceProfileOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ModifyInstanceProfileErrorBody]:
        """Modifies the specified instance profile using the provided parameters. Required permissions:
        dms:UpdateInstanceProfile. For more information, see Actions, resources, and condition keys for Database
        Migration Service. All migration projects associated with the instance profile must be deleted or modified
        before you can modify the instance profile.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ModifyInstanceProfile"),
            headers=[
                param[XAmzTargetModifyInstanceProfileOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=modify_instance_profile_error_mapper,
            request_options=request_options,
        )


class AsyncInstanceProfileApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_instance_profile(
        self,
        x_amz_target: XAmzTargetAwsDatabaseMigrationServiceInstanceProfileApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateInstanceProfileErrorBody]:
        """Creates the instance profile using the specified parameters. Required permissions: dms:CreateInstanceProfile.
        For more information, see Actions, resources, and condition keys for Database Migration Service.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateInstanceProfile"),
            headers=[
                param[XAmzTargetAwsDatabaseMigrationServiceInstanceProfileApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_instance_profile_error_mapper,
            request_options=request_options,
        )

    async def delete_instance_profile(
        self,
        x_amz_target: XAmzTargetDeleteInstanceProfileOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteInstanceProfileErrorBody]:
        """Deletes the specified instance profile. Required permissions: dms:DeleteInstanceProfile. For more
        information, see Actions, resources, and condition keys for Database Migration Service. All migration projects
        associated with the instance profile must be deleted or modified before you can delete the instance profile.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteInstanceProfile"),
            headers=[
                param[XAmzTargetDeleteInstanceProfileOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_instance_profile_error_mapper,
            request_options=request_options,
        )

    async def describe_instance_profiles(
        self,
        x_amz_target: XAmzTargetDescribeInstanceProfilesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeInstanceProfilesErrorBody]:
        """Returns a paginated list of instance profiles for your account in the current region. Required permissions:
        dms:ListInstanceProfiles. For more information, see Actions, resources, and condition keys for Database
        Migration Service.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeInstanceProfiles"),
            headers=[
                param[XAmzTargetDescribeInstanceProfilesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_instance_profiles_error_mapper,
            request_options=request_options,
        )

    async def modify_instance_profile(
        self,
        x_amz_target: XAmzTargetModifyInstanceProfileOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ModifyInstanceProfileErrorBody]:
        """Modifies the specified instance profile using the provided parameters. Required permissions:
        dms:UpdateInstanceProfile. For more information, see Actions, resources, and condition keys for Database
        Migration Service. All migration projects associated with the instance profile must be deleted or modified
        before you can modify the instance profile.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ModifyInstanceProfile"),
            headers=[
                param[XAmzTargetModifyInstanceProfileOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=modify_instance_profile_error_mapper,
            request_options=request_options,
        )
