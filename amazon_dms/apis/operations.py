from __future__ import annotations

from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RawError,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_empty_response,
    empty_response,
    param,
    raw_error_response,
    unwrap,
)
from ..errors.describe_conversion_configuration_error import (
    DescribeConversionConfigurationErrorBody,
    describe_conversion_configuration_error_mapper,
)
from ..errors.describe_metadata_model_children_error import (
    DescribeMetadataModelChildrenErrorBody,
    describe_metadata_model_children_error_mapper,
)
from ..errors.describe_metadata_model_error import DescribeMetadataModelErrorBody, describe_metadata_model_error_mapper
from ..errors.describe_metadata_model_exports_as_script_error import (
    DescribeMetadataModelExportsAsScriptErrorBody,
    describe_metadata_model_exports_as_script_error_mapper,
)
from ..errors.describe_metadata_model_exports_to_target_error import (
    DescribeMetadataModelExportsToTargetErrorBody,
    describe_metadata_model_exports_to_target_error_mapper,
)
from ..errors.describe_metadata_model_imports_error import (
    DescribeMetadataModelImportsErrorBody,
    describe_metadata_model_imports_error_mapper,
)
from ..errors.describe_replication_table_statistics_error import (
    DescribeReplicationTableStatisticsErrorBody,
    describe_replication_table_statistics_error_mapper,
)
from ..errors.get_target_selection_rules_error import (
    GetTargetSelectionRulesErrorBody,
    get_target_selection_rules_error_mapper,
)
from ..errors.modify_conversion_configuration_error import (
    ModifyConversionConfigurationErrorBody,
    modify_conversion_configuration_error_mapper,
)
from ..errors.move_replication_task2_error import MoveReplicationTask2ErrorBody, move_replication_task2_error_mapper
from ..errors.reboot_replication_instance2_error import (
    RebootReplicationInstance2ErrorBody,
    reboot_replication_instance2_error_mapper,
)
from ..errors.refresh_schemas2_error import RefreshSchemas2ErrorBody, refresh_schemas2_error_mapper
from ..errors.reload_replication_tables_error import (
    ReloadReplicationTablesErrorBody,
    reload_replication_tables_error_mapper,
)
from ..errors.reload_tables2_error import ReloadTables2ErrorBody, reload_tables2_error_mapper
from ..errors.start_extension_pack_association_error import (
    StartExtensionPackAssociationErrorBody,
    start_extension_pack_association_error_mapper,
)
from ..errors.start_metadata_model_export_as_script_error import (
    StartMetadataModelExportAsScriptErrorBody,
    start_metadata_model_export_as_script_error_mapper,
)
from ..errors.start_metadata_model_export_to_target_error import (
    StartMetadataModelExportToTargetErrorBody,
    start_metadata_model_export_to_target_error_mapper,
)
from ..errors.start_metadata_model_import_error import (
    StartMetadataModelImportErrorBody,
    start_metadata_model_import_error_mapper,
)
from ..models.enums.x_amz_target_describe_conversion_configuration import XAmzTargetDescribeConversionConfigurationOrStr
from ..models.enums.x_amz_target_describe_engine_versions import XAmzTargetDescribeEngineVersionsOrStr
from ..models.enums.x_amz_target_describe_extension_pack_associations import (
    XAmzTargetDescribeExtensionPackAssociationsOrStr,
)
from ..models.enums.x_amz_target_describe_metadata_model import XAmzTargetDescribeMetadataModelOrStr
from ..models.enums.x_amz_target_describe_metadata_model_children import XAmzTargetDescribeMetadataModelChildrenOrStr
from ..models.enums.x_amz_target_describe_metadata_model_exports_as_script import (
    XAmzTargetDescribeMetadataModelExportsAsScriptOrStr,
)
from ..models.enums.x_amz_target_describe_metadata_model_exports_to_target import (
    XAmzTargetDescribeMetadataModelExportsToTargetOrStr,
)
from ..models.enums.x_amz_target_describe_metadata_model_imports import XAmzTargetDescribeMetadataModelImportsOrStr
from ..models.enums.x_amz_target_describe_replication_table_statistics import (
    XAmzTargetDescribeReplicationTableStatisticsOrStr,
)
from ..models.enums.x_amz_target_get_target_selection_rules import XAmzTargetGetTargetSelectionRulesOrStr
from ..models.enums.x_amz_target_modify_conversion_configuration import XAmzTargetModifyConversionConfigurationOrStr
from ..models.enums.x_amz_target_move_replication_task import XAmzTargetMoveReplicationTaskOrStr
from ..models.enums.x_amz_target_reboot_replication_instance import XAmzTargetRebootReplicationInstanceOrStr
from ..models.enums.x_amz_target_refresh_schemas import XAmzTargetRefreshSchemasOrStr
from ..models.enums.x_amz_target_reload_replication_tables import XAmzTargetReloadReplicationTablesOrStr
from ..models.enums.x_amz_target_reload_tables import XAmzTargetReloadTablesOrStr
from ..models.enums.x_amz_target_start_extension_pack_association import XAmzTargetStartExtensionPackAssociationOrStr
from ..models.enums.x_amz_target_start_metadata_model_export_as_script import (
    XAmzTargetStartMetadataModelExportAsScriptOrStr,
)
from ..models.enums.x_amz_target_start_metadata_model_export_to_target import (
    XAmzTargetStartMetadataModelExportToTargetOrStr,
)
from ..models.enums.x_amz_target_start_metadata_model_import import XAmzTargetStartMetadataModelImportOrStr
from ..server.server import Server


class Operations:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = OperationsWithRawResponse(client, server, auth)

    def describe_conversion_configuration(
        self,
        x_amz_target: XAmzTargetDescribeConversionConfigurationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns configuration parameters for a schema conversion project. Required permissions:
        dms:DescribeConversionConfiguration. For more information, see Actions, resources, and condition keys for
        Database Migration Service.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundFault ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_conversion_configuration(x_amz_target, request_options=request_options)
        )

    def describe_engine_versions(
        self,
        x_amz_target: XAmzTargetDescribeEngineVersionsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns information about the replication instance versions used in the project.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_engine_versions(x_amz_target, request_options=request_options))

    def describe_extension_pack_associations(
        self,
        x_amz_target: XAmzTargetDescribeExtensionPackAssociationsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a paginated list of extension pack installation requests for a migration project, initiated by
        StartExtensionPackAssociation. Required permissions: dms:ListExtensionPacks. For more information, see Actions,
        resources, and condition keys for Database Migration Service.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_extension_pack_associations(x_amz_target, request_options=request_options)
        )

    def describe_metadata_model(
        self, x_amz_target: XAmzTargetDescribeMetadataModelOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Gets detailed information about the specified metadata model, including its definition and corresponding
        converted objects in the target database if applicable. Required permissions: dms:DescribeMetadataModel. For
        more information, see Actions, resources, and condition keys for Database Migration Service.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedFault; ResourceNotFoundFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_metadata_model(x_amz_target, request_options=request_options))

    def describe_metadata_model_children(
        self,
        x_amz_target: XAmzTargetDescribeMetadataModelChildrenOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Gets a list of child metadata models for the specified metadata model in the database hierarchy. Required
        permissions: dms:DescribeMetadataModelChildren. For more information, see Actions, resources, and condition keys
        for Database Migration Service.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedFault; ResourceNotFoundFault ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_metadata_model_children(x_amz_target, request_options=request_options)
        )

    def describe_metadata_model_exports_as_script(
        self,
        x_amz_target: XAmzTargetDescribeMetadataModelExportsAsScriptOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a paginated list of metadata model export requests for a migration project, initiated by
        StartMetadataModelExportAsScript. Required permissions: dms:ListMetadataModelExports. For more information, see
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
            self._with_raw_response.describe_metadata_model_exports_as_script(
                x_amz_target, request_options=request_options
            ),
        )

    def describe_metadata_model_exports_to_target(
        self,
        x_amz_target: XAmzTargetDescribeMetadataModelExportsToTargetOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a paginated list of metadata model export requests for a migration project, initiated by
        StartMetadataModelExportToTarget. Required permissions: dms:ListMetadataModelExports. For more information, see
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
            self._with_raw_response.describe_metadata_model_exports_to_target(
                x_amz_target, request_options=request_options
            ),
        )

    def describe_metadata_model_imports(
        self,
        x_amz_target: XAmzTargetDescribeMetadataModelImportsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a paginated list of metadata model import requests for a migration project, initiated by
        StartMetadataModelImport. Required permissions: dms:DescribeMetadataModelImports. For more information, see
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
            self._with_raw_response.describe_metadata_model_imports(x_amz_target, request_options=request_options)
        )

    def describe_replication_table_statistics(
        self,
        x_amz_target: XAmzTargetDescribeReplicationTableStatisticsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns table and schema statistics for one or more provisioned replications that use a given DMS Serverless
        replication configuration.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidResourceStateFault; ResourceNotFoundFault ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_replication_table_statistics(x_amz_target, request_options=request_options)
        )

    def get_target_selection_rules(
        self,
        x_amz_target: XAmzTargetGetTargetSelectionRulesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Converts source selection rules into their target counterparts for schema conversion operations. Required
        permissions: dms:GetTargetSelectionRules. For more information, see Actions, resources, and condition keys for
        Database Migration Service.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedFault; InvalidResourceStateFault; ResourceNotFoundFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_target_selection_rules(x_amz_target, request_options=request_options))

    def modify_conversion_configuration(
        self,
        x_amz_target: XAmzTargetModifyConversionConfigurationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies the specified schema conversion configuration using the provided parameters. Required permissions:
        dms:UpdateConversionConfiguration. For more information, see Actions, resources, and condition keys for Database
        Migration Service.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidResourceStateFault; ResourceNotFoundFault ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.modify_conversion_configuration(x_amz_target, request_options=request_options)
        )

    def move_replication_task2(
        self, x_amz_target: XAmzTargetMoveReplicationTaskOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Moves a replication task from its current replication instance to a different target replication instance
        using the specified parameters. The target replication instance must be created with the same or later DMS
        version as the current replication instance.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedFault; InvalidResourceStateFault; KMSKeyNotAccessibleFault; ResourceNotFoundFault;
                ResourceQuotaExceededFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.move_replication_task2(x_amz_target, request_options=request_options))

    def reboot_replication_instance2(
        self,
        x_amz_target: XAmzTargetRebootReplicationInstanceOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Reboots a replication instance. Rebooting results in a momentary outage, until the replication instance
        becomes available again.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidResourceStateFault; ResourceNotFoundFault ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.reboot_replication_instance2(x_amz_target, request_options=request_options)
        )

    def refresh_schemas2(
        self, x_amz_target: XAmzTargetRefreshSchemasOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Populates the schema for the specified endpoint. This is an asynchronous operation and can take several
        minutes. You can check the status of this operation by calling the DescribeRefreshSchemasStatus operation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidResourceStateFault; KMSKeyNotAccessibleFault; ResourceNotFoundFault;
                ResourceQuotaExceededFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.refresh_schemas2(x_amz_target, request_options=request_options))

    def reload_replication_tables(
        self,
        x_amz_target: XAmzTargetReloadReplicationTablesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Reloads the target database table with the source data for a given DMS Serverless replication configuration.
        You can only use this operation with a task in the RUNNING state, otherwise the service will throw an
        InvalidResourceStateFault exception.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidResourceStateFault; ResourceNotFoundFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.reload_replication_tables(x_amz_target, request_options=request_options))

    def reload_tables2(
        self, x_amz_target: XAmzTargetReloadTablesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Reloads the target database table with the source data. You can only use this operation with a task in the
        RUNNING state, otherwise the service will throw an InvalidResourceStateFault exception.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidResourceStateFault; ResourceNotFoundFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.reload_tables2(x_amz_target, request_options=request_options))

    def start_extension_pack_association(
        self,
        x_amz_target: XAmzTargetStartExtensionPackAssociationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Queues the installation of the extension pack on your target database. If other requests created by Start*
        operations are already in the migration project's queue, the installation begins after they complete. This
        operation requires a non-virtual target data provider. If the extension pack already exists, the operation
        reinstalls it. To ensure compatibility, reconvert your database objects if the version has changed since your
        last conversion. For more information, see Using extension packs in DMS Schema Conversion. To check the status
        of the request, call DescribeExtensionPackAssociations using the returned RequestIdentifier as a filter.
        Required permissions: dms:AssociateExtensionPack. For more information, see Actions, resources, and condition
        keys for Database Migration Service.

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
            self._with_raw_response.start_extension_pack_association(x_amz_target, request_options=request_options)
        )

    def start_metadata_model_export_as_script(
        self,
        x_amz_target: XAmzTargetStartMetadataModelExportAsScriptOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Queues an export of metadata models (database objects such as tables, views, and procedures) as a data
        definition language (DDL) script. The script is stored as a ZIP archive in the Amazon S3 bucket associated with
        the migration project. If other requests created by Start* operations are already in the migration project's
        queue, the export begins after they complete. When exporting from the target metadata tree, the export applies
        only to metadata models created by conversion. Metadata models imported from the database are skipped. To check
        the status of the export request, call DescribeMetadataModelExportsAsScript using the returned RequestIdentifier
        as a filter. Required permissions: dms:StartMetadataModelExportAsScripts. For more information, see Actions,
        resources, and condition keys for Database Migration Service.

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
            self._with_raw_response.start_metadata_model_export_as_script(x_amz_target, request_options=request_options)
        )

    def start_metadata_model_export_to_target(
        self,
        x_amz_target: XAmzTargetStartMetadataModelExportToTargetOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Queues an export of the selected converted metadata models (database objects such as tables, views, and
        procedures) to your target database. If other requests created by Start* operations are already in the migration
        project's queue, the export begins after they complete. This operation requires a non-virtual target data
        provider. The export applies only metadata models created by conversion. Metadata models imported from the
        database are skipped. If objects with the same name already exist on the target database, the export overwrites
        them. The operation installs the extension pack on the target database. For more information, see Using
        extension packs in DMS Schema Conversion. To check the status of the export request, call
        DescribeMetadataModelExportsToTarget using the returned RequestIdentifier as a filter. Required permissions:
        dms:StartMetadataModelExportToTarget. For more information, see Actions, resources, and condition keys for
        Database Migration Service.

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
            self._with_raw_response.start_metadata_model_export_to_target(x_amz_target, request_options=request_options)
        )

    def start_metadata_model_import(
        self,
        x_amz_target: XAmzTargetStartMetadataModelImportOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Queues an import of metadata models (database objects such as tables, views, and procedures) from your data
        provider into the metadata tree. If other requests created by Start* operations are already in the migration
        project's queue, the import begins after they complete. To check the status of the import request, call
        DescribeMetadataModelImports using the returned RequestIdentifier as a filter. Required permissions:
        dms:StartMetadataModelImport. For more information, see Actions, resources, and condition keys for Database
        Migration Service.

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
            self._with_raw_response.start_metadata_model_import(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> OperationsWithRawResponse:
        return self._with_raw_response


class AsyncOperations:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncOperationsWithRawResponse(client, server, auth)

    async def describe_conversion_configuration(
        self,
        x_amz_target: XAmzTargetDescribeConversionConfigurationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns configuration parameters for a schema conversion project. Required permissions:
        dms:DescribeConversionConfiguration. For more information, see Actions, resources, and condition keys for
        Database Migration Service.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundFault ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_conversion_configuration(
                x_amz_target, request_options=request_options
            ),
        )

    async def describe_engine_versions(
        self,
        x_amz_target: XAmzTargetDescribeEngineVersionsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns information about the replication instance versions used in the project.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_engine_versions(x_amz_target, request_options=request_options)
        )

    async def describe_extension_pack_associations(
        self,
        x_amz_target: XAmzTargetDescribeExtensionPackAssociationsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a paginated list of extension pack installation requests for a migration project, initiated by
        StartExtensionPackAssociation. Required permissions: dms:ListExtensionPacks. For more information, see Actions,
        resources, and condition keys for Database Migration Service.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_extension_pack_associations(
                x_amz_target, request_options=request_options
            ),
        )

    async def describe_metadata_model(
        self,
        x_amz_target: XAmzTargetDescribeMetadataModelOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Gets detailed information about the specified metadata model, including its definition and corresponding
        converted objects in the target database if applicable. Required permissions: dms:DescribeMetadataModel. For
        more information, see Actions, resources, and condition keys for Database Migration Service.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedFault; ResourceNotFoundFault ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_metadata_model(x_amz_target, request_options=request_options)
        )

    async def describe_metadata_model_children(
        self,
        x_amz_target: XAmzTargetDescribeMetadataModelChildrenOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Gets a list of child metadata models for the specified metadata model in the database hierarchy. Required
        permissions: dms:DescribeMetadataModelChildren. For more information, see Actions, resources, and condition keys
        for Database Migration Service.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedFault; ResourceNotFoundFault ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_metadata_model_children(
                x_amz_target, request_options=request_options
            ),
        )

    async def describe_metadata_model_exports_as_script(
        self,
        x_amz_target: XAmzTargetDescribeMetadataModelExportsAsScriptOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a paginated list of metadata model export requests for a migration project, initiated by
        StartMetadataModelExportAsScript. Required permissions: dms:ListMetadataModelExports. For more information, see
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
            await self._with_raw_response.describe_metadata_model_exports_as_script(
                x_amz_target, request_options=request_options
            ),
        )

    async def describe_metadata_model_exports_to_target(
        self,
        x_amz_target: XAmzTargetDescribeMetadataModelExportsToTargetOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a paginated list of metadata model export requests for a migration project, initiated by
        StartMetadataModelExportToTarget. Required permissions: dms:ListMetadataModelExports. For more information, see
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
            await self._with_raw_response.describe_metadata_model_exports_to_target(
                x_amz_target, request_options=request_options
            ),
        )

    async def describe_metadata_model_imports(
        self,
        x_amz_target: XAmzTargetDescribeMetadataModelImportsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a paginated list of metadata model import requests for a migration project, initiated by
        StartMetadataModelImport. Required permissions: dms:DescribeMetadataModelImports. For more information, see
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
            await self._with_raw_response.describe_metadata_model_imports(x_amz_target, request_options=request_options)
        )

    async def describe_replication_table_statistics(
        self,
        x_amz_target: XAmzTargetDescribeReplicationTableStatisticsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns table and schema statistics for one or more provisioned replications that use a given DMS Serverless
        replication configuration.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidResourceStateFault; ResourceNotFoundFault ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_replication_table_statistics(
                x_amz_target, request_options=request_options
            ),
        )

    async def get_target_selection_rules(
        self,
        x_amz_target: XAmzTargetGetTargetSelectionRulesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Converts source selection rules into their target counterparts for schema conversion operations. Required
        permissions: dms:GetTargetSelectionRules. For more information, see Actions, resources, and condition keys for
        Database Migration Service.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedFault; InvalidResourceStateFault; ResourceNotFoundFault ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_target_selection_rules(x_amz_target, request_options=request_options)
        )

    async def modify_conversion_configuration(
        self,
        x_amz_target: XAmzTargetModifyConversionConfigurationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies the specified schema conversion configuration using the provided parameters. Required permissions:
        dms:UpdateConversionConfiguration. For more information, see Actions, resources, and condition keys for Database
        Migration Service.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidResourceStateFault; ResourceNotFoundFault ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.modify_conversion_configuration(x_amz_target, request_options=request_options)
        )

    async def move_replication_task2(
        self,
        x_amz_target: XAmzTargetMoveReplicationTaskOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Moves a replication task from its current replication instance to a different target replication instance
        using the specified parameters. The target replication instance must be created with the same or later DMS
        version as the current replication instance.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedFault; InvalidResourceStateFault; KMSKeyNotAccessibleFault; ResourceNotFoundFault;
                ResourceQuotaExceededFault ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.move_replication_task2(x_amz_target, request_options=request_options)
        )

    async def reboot_replication_instance2(
        self,
        x_amz_target: XAmzTargetRebootReplicationInstanceOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Reboots a replication instance. Rebooting results in a momentary outage, until the replication instance
        becomes available again.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidResourceStateFault; ResourceNotFoundFault ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.reboot_replication_instance2(x_amz_target, request_options=request_options)
        )

    async def refresh_schemas2(
        self, x_amz_target: XAmzTargetRefreshSchemasOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Populates the schema for the specified endpoint. This is an asynchronous operation and can take several
        minutes. You can check the status of this operation by calling the DescribeRefreshSchemasStatus operation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidResourceStateFault; KMSKeyNotAccessibleFault; ResourceNotFoundFault;
                ResourceQuotaExceededFault ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.refresh_schemas2(x_amz_target, request_options=request_options))

    async def reload_replication_tables(
        self,
        x_amz_target: XAmzTargetReloadReplicationTablesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Reloads the target database table with the source data for a given DMS Serverless replication configuration.
        You can only use this operation with a task in the RUNNING state, otherwise the service will throw an
        InvalidResourceStateFault exception.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidResourceStateFault; ResourceNotFoundFault ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.reload_replication_tables(x_amz_target, request_options=request_options)
        )

    async def reload_tables2(
        self, x_amz_target: XAmzTargetReloadTablesOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Reloads the target database table with the source data. You can only use this operation with a task in the
        RUNNING state, otherwise the service will throw an InvalidResourceStateFault exception.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidResourceStateFault; ResourceNotFoundFault ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.reload_tables2(x_amz_target, request_options=request_options))

    async def start_extension_pack_association(
        self,
        x_amz_target: XAmzTargetStartExtensionPackAssociationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Queues the installation of the extension pack on your target database. If other requests created by Start*
        operations are already in the migration project's queue, the installation begins after they complete. This
        operation requires a non-virtual target data provider. If the extension pack already exists, the operation
        reinstalls it. To ensure compatibility, reconvert your database objects if the version has changed since your
        last conversion. For more information, see Using extension packs in DMS Schema Conversion. To check the status
        of the request, call DescribeExtensionPackAssociations using the returned RequestIdentifier as a filter.
        Required permissions: dms:AssociateExtensionPack. For more information, see Actions, resources, and condition
        keys for Database Migration Service.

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
            await self._with_raw_response.start_extension_pack_association(
                x_amz_target, request_options=request_options
            ),
        )

    async def start_metadata_model_export_as_script(
        self,
        x_amz_target: XAmzTargetStartMetadataModelExportAsScriptOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Queues an export of metadata models (database objects such as tables, views, and procedures) as a data
        definition language (DDL) script. The script is stored as a ZIP archive in the Amazon S3 bucket associated with
        the migration project. If other requests created by Start* operations are already in the migration project's
        queue, the export begins after they complete. When exporting from the target metadata tree, the export applies
        only to metadata models created by conversion. Metadata models imported from the database are skipped. To check
        the status of the export request, call DescribeMetadataModelExportsAsScript using the returned RequestIdentifier
        as a filter. Required permissions: dms:StartMetadataModelExportAsScripts. For more information, see Actions,
        resources, and condition keys for Database Migration Service.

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
            await self._with_raw_response.start_metadata_model_export_as_script(
                x_amz_target, request_options=request_options
            ),
        )

    async def start_metadata_model_export_to_target(
        self,
        x_amz_target: XAmzTargetStartMetadataModelExportToTargetOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Queues an export of the selected converted metadata models (database objects such as tables, views, and
        procedures) to your target database. If other requests created by Start* operations are already in the migration
        project's queue, the export begins after they complete. This operation requires a non-virtual target data
        provider. The export applies only metadata models created by conversion. Metadata models imported from the
        database are skipped. If objects with the same name already exist on the target database, the export overwrites
        them. The operation installs the extension pack on the target database. For more information, see Using
        extension packs in DMS Schema Conversion. To check the status of the export request, call
        DescribeMetadataModelExportsToTarget using the returned RequestIdentifier as a filter. Required permissions:
        dms:StartMetadataModelExportToTarget. For more information, see Actions, resources, and condition keys for
        Database Migration Service.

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
            await self._with_raw_response.start_metadata_model_export_to_target(
                x_amz_target, request_options=request_options
            ),
        )

    async def start_metadata_model_import(
        self,
        x_amz_target: XAmzTargetStartMetadataModelImportOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Queues an import of metadata models (database objects such as tables, views, and procedures) from your data
        provider into the metadata tree. If other requests created by Start* operations are already in the migration
        project's queue, the import begins after they complete. To check the status of the import request, call
        DescribeMetadataModelImports using the returned RequestIdentifier as a filter. Required permissions:
        dms:StartMetadataModelImport. For more information, see Actions, resources, and condition keys for Database
        Migration Service.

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
            await self._with_raw_response.start_metadata_model_import(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncOperationsWithRawResponse:
        return self._with_raw_response


class OperationsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def describe_conversion_configuration(
        self,
        x_amz_target: XAmzTargetDescribeConversionConfigurationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeConversionConfigurationErrorBody]:
        """Returns configuration parameters for a schema conversion project. Required permissions:
        dms:DescribeConversionConfiguration. For more information, see Actions, resources, and condition keys for
        Database Migration Service.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeConversionConfiguration"),
            headers=[
                param[XAmzTargetDescribeConversionConfigurationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_conversion_configuration_error_mapper,
            request_options=request_options,
        )

    def describe_engine_versions(
        self,
        x_amz_target: XAmzTargetDescribeEngineVersionsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Returns information about the replication instance versions used in the project.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeEngineVersions"),
            headers=[
                param[XAmzTargetDescribeEngineVersionsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def describe_extension_pack_associations(
        self,
        x_amz_target: XAmzTargetDescribeExtensionPackAssociationsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Returns a paginated list of extension pack installation requests for a migration project, initiated by
        StartExtensionPackAssociation. Required permissions: dms:ListExtensionPacks. For more information, see Actions,
        resources, and condition keys for Database Migration Service.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeExtensionPackAssociations"),
            headers=[
                param[XAmzTargetDescribeExtensionPackAssociationsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def describe_metadata_model(
        self, x_amz_target: XAmzTargetDescribeMetadataModelOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeMetadataModelErrorBody]:
        """Gets detailed information about the specified metadata model, including its definition and corresponding
        converted objects in the target database if applicable. Required permissions: dms:DescribeMetadataModel. For
        more information, see Actions, resources, and condition keys for Database Migration Service.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeMetadataModel"),
            headers=[
                param[XAmzTargetDescribeMetadataModelOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_metadata_model_error_mapper,
            request_options=request_options,
        )

    def describe_metadata_model_children(
        self,
        x_amz_target: XAmzTargetDescribeMetadataModelChildrenOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeMetadataModelChildrenErrorBody]:
        """Gets a list of child metadata models for the specified metadata model in the database hierarchy. Required
        permissions: dms:DescribeMetadataModelChildren. For more information, see Actions, resources, and condition keys
        for Database Migration Service.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeMetadataModelChildren"),
            headers=[
                param[XAmzTargetDescribeMetadataModelChildrenOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_metadata_model_children_error_mapper,
            request_options=request_options,
        )

    def describe_metadata_model_exports_as_script(
        self,
        x_amz_target: XAmzTargetDescribeMetadataModelExportsAsScriptOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeMetadataModelExportsAsScriptErrorBody]:
        """Returns a paginated list of metadata model export requests for a migration project, initiated by
        StartMetadataModelExportAsScript. Required permissions: dms:ListMetadataModelExports. For more information, see
        Actions, resources, and condition keys for Database Migration Service.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeMetadataModelExportsAsScript"),
            headers=[
                param[XAmzTargetDescribeMetadataModelExportsAsScriptOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_metadata_model_exports_as_script_error_mapper,
            request_options=request_options,
        )

    def describe_metadata_model_exports_to_target(
        self,
        x_amz_target: XAmzTargetDescribeMetadataModelExportsToTargetOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeMetadataModelExportsToTargetErrorBody]:
        """Returns a paginated list of metadata model export requests for a migration project, initiated by
        StartMetadataModelExportToTarget. Required permissions: dms:ListMetadataModelExports. For more information, see
        Actions, resources, and condition keys for Database Migration Service.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeMetadataModelExportsToTarget"),
            headers=[
                param[XAmzTargetDescribeMetadataModelExportsToTargetOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_metadata_model_exports_to_target_error_mapper,
            request_options=request_options,
        )

    def describe_metadata_model_imports(
        self,
        x_amz_target: XAmzTargetDescribeMetadataModelImportsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeMetadataModelImportsErrorBody]:
        """Returns a paginated list of metadata model import requests for a migration project, initiated by
        StartMetadataModelImport. Required permissions: dms:DescribeMetadataModelImports. For more information, see
        Actions, resources, and condition keys for Database Migration Service.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeMetadataModelImports"),
            headers=[
                param[XAmzTargetDescribeMetadataModelImportsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_metadata_model_imports_error_mapper,
            request_options=request_options,
        )

    def describe_replication_table_statistics(
        self,
        x_amz_target: XAmzTargetDescribeReplicationTableStatisticsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeReplicationTableStatisticsErrorBody]:
        """Returns table and schema statistics for one or more provisioned replications that use a given DMS Serverless
        replication configuration.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeReplicationTableStatistics"),
            headers=[
                param[XAmzTargetDescribeReplicationTableStatisticsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_replication_table_statistics_error_mapper,
            request_options=request_options,
        )

    def get_target_selection_rules(
        self,
        x_amz_target: XAmzTargetGetTargetSelectionRulesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetTargetSelectionRulesErrorBody]:
        """Converts source selection rules into their target counterparts for schema conversion operations. Required
        permissions: dms:GetTargetSelectionRules. For more information, see Actions, resources, and condition keys for
        Database Migration Service.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetTargetSelectionRules"),
            headers=[
                param[XAmzTargetGetTargetSelectionRulesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_target_selection_rules_error_mapper,
            request_options=request_options,
        )

    def modify_conversion_configuration(
        self,
        x_amz_target: XAmzTargetModifyConversionConfigurationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ModifyConversionConfigurationErrorBody]:
        """Modifies the specified schema conversion configuration using the provided parameters. Required permissions:
        dms:UpdateConversionConfiguration. For more information, see Actions, resources, and condition keys for Database
        Migration Service.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ModifyConversionConfiguration"),
            headers=[
                param[XAmzTargetModifyConversionConfigurationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=modify_conversion_configuration_error_mapper,
            request_options=request_options,
        )

    def move_replication_task2(
        self, x_amz_target: XAmzTargetMoveReplicationTaskOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, MoveReplicationTask2ErrorBody]:
        """Moves a replication task from its current replication instance to a different target replication instance
        using the specified parameters. The target replication instance must be created with the same or later DMS
        version as the current replication instance.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#MoveReplicationTask"),
            headers=[
                param[XAmzTargetMoveReplicationTaskOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=move_replication_task2_error_mapper,
            request_options=request_options,
        )

    def reboot_replication_instance2(
        self,
        x_amz_target: XAmzTargetRebootReplicationInstanceOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RebootReplicationInstance2ErrorBody]:
        """Reboots a replication instance. Rebooting results in a momentary outage, until the replication instance
        becomes available again.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#RebootReplicationInstance"),
            headers=[
                param[XAmzTargetRebootReplicationInstanceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=reboot_replication_instance2_error_mapper,
            request_options=request_options,
        )

    def refresh_schemas2(
        self, x_amz_target: XAmzTargetRefreshSchemasOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, RefreshSchemas2ErrorBody]:
        """Populates the schema for the specified endpoint. This is an asynchronous operation and can take several
        minutes. You can check the status of this operation by calling the DescribeRefreshSchemasStatus operation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#RefreshSchemas"),
            headers=[
                param[XAmzTargetRefreshSchemasOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=refresh_schemas2_error_mapper,
            request_options=request_options,
        )

    def reload_replication_tables(
        self,
        x_amz_target: XAmzTargetReloadReplicationTablesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ReloadReplicationTablesErrorBody]:
        """Reloads the target database table with the source data for a given DMS Serverless replication configuration.
        You can only use this operation with a task in the RUNNING state, otherwise the service will throw an
        InvalidResourceStateFault exception.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ReloadReplicationTables"),
            headers=[
                param[XAmzTargetReloadReplicationTablesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=reload_replication_tables_error_mapper,
            request_options=request_options,
        )

    def reload_tables2(
        self, x_amz_target: XAmzTargetReloadTablesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ReloadTables2ErrorBody]:
        """Reloads the target database table with the source data. You can only use this operation with a task in the
        RUNNING state, otherwise the service will throw an InvalidResourceStateFault exception.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ReloadTables"),
            headers=[
                param[XAmzTargetReloadTablesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=reload_tables2_error_mapper,
            request_options=request_options,
        )

    def start_extension_pack_association(
        self,
        x_amz_target: XAmzTargetStartExtensionPackAssociationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, StartExtensionPackAssociationErrorBody]:
        """Queues the installation of the extension pack on your target database. If other requests created by Start*
        operations are already in the migration project's queue, the installation begins after they complete. This
        operation requires a non-virtual target data provider. If the extension pack already exists, the operation
        reinstalls it. To ensure compatibility, reconvert your database objects if the version has changed since your
        last conversion. For more information, see Using extension packs in DMS Schema Conversion. To check the status
        of the request, call DescribeExtensionPackAssociations using the returned RequestIdentifier as a filter.
        Required permissions: dms:AssociateExtensionPack. For more information, see Actions, resources, and condition
        keys for Database Migration Service.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#StartExtensionPackAssociation"),
            headers=[
                param[XAmzTargetStartExtensionPackAssociationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=start_extension_pack_association_error_mapper,
            request_options=request_options,
        )

    def start_metadata_model_export_as_script(
        self,
        x_amz_target: XAmzTargetStartMetadataModelExportAsScriptOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, StartMetadataModelExportAsScriptErrorBody]:
        """Queues an export of metadata models (database objects such as tables, views, and procedures) as a data
        definition language (DDL) script. The script is stored as a ZIP archive in the Amazon S3 bucket associated with
        the migration project. If other requests created by Start* operations are already in the migration project's
        queue, the export begins after they complete. When exporting from the target metadata tree, the export applies
        only to metadata models created by conversion. Metadata models imported from the database are skipped. To check
        the status of the export request, call DescribeMetadataModelExportsAsScript using the returned RequestIdentifier
        as a filter. Required permissions: dms:StartMetadataModelExportAsScripts. For more information, see Actions,
        resources, and condition keys for Database Migration Service.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#StartMetadataModelExportAsScript"),
            headers=[
                param[XAmzTargetStartMetadataModelExportAsScriptOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=start_metadata_model_export_as_script_error_mapper,
            request_options=request_options,
        )

    def start_metadata_model_export_to_target(
        self,
        x_amz_target: XAmzTargetStartMetadataModelExportToTargetOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, StartMetadataModelExportToTargetErrorBody]:
        """Queues an export of the selected converted metadata models (database objects such as tables, views, and
        procedures) to your target database. If other requests created by Start* operations are already in the migration
        project's queue, the export begins after they complete. This operation requires a non-virtual target data
        provider. The export applies only metadata models created by conversion. Metadata models imported from the
        database are skipped. If objects with the same name already exist on the target database, the export overwrites
        them. The operation installs the extension pack on the target database. For more information, see Using
        extension packs in DMS Schema Conversion. To check the status of the export request, call
        DescribeMetadataModelExportsToTarget using the returned RequestIdentifier as a filter. Required permissions:
        dms:StartMetadataModelExportToTarget. For more information, see Actions, resources, and condition keys for
        Database Migration Service.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#StartMetadataModelExportToTarget"),
            headers=[
                param[XAmzTargetStartMetadataModelExportToTargetOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=start_metadata_model_export_to_target_error_mapper,
            request_options=request_options,
        )

    def start_metadata_model_import(
        self,
        x_amz_target: XAmzTargetStartMetadataModelImportOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, StartMetadataModelImportErrorBody]:
        """Queues an import of metadata models (database objects such as tables, views, and procedures) from your data
        provider into the metadata tree. If other requests created by Start* operations are already in the migration
        project's queue, the import begins after they complete. To check the status of the import request, call
        DescribeMetadataModelImports using the returned RequestIdentifier as a filter. Required permissions:
        dms:StartMetadataModelImport. For more information, see Actions, resources, and condition keys for Database
        Migration Service.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#StartMetadataModelImport"),
            headers=[
                param[XAmzTargetStartMetadataModelImportOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=start_metadata_model_import_error_mapper,
            request_options=request_options,
        )


class AsyncOperationsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def describe_conversion_configuration(
        self,
        x_amz_target: XAmzTargetDescribeConversionConfigurationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeConversionConfigurationErrorBody]:
        """Returns configuration parameters for a schema conversion project. Required permissions:
        dms:DescribeConversionConfiguration. For more information, see Actions, resources, and condition keys for
        Database Migration Service.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeConversionConfiguration"),
            headers=[
                param[XAmzTargetDescribeConversionConfigurationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_conversion_configuration_error_mapper,
            request_options=request_options,
        )

    async def describe_engine_versions(
        self,
        x_amz_target: XAmzTargetDescribeEngineVersionsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Returns information about the replication instance versions used in the project.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeEngineVersions"),
            headers=[
                param[XAmzTargetDescribeEngineVersionsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def describe_extension_pack_associations(
        self,
        x_amz_target: XAmzTargetDescribeExtensionPackAssociationsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Returns a paginated list of extension pack installation requests for a migration project, initiated by
        StartExtensionPackAssociation. Required permissions: dms:ListExtensionPacks. For more information, see Actions,
        resources, and condition keys for Database Migration Service.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeExtensionPackAssociations"),
            headers=[
                param[XAmzTargetDescribeExtensionPackAssociationsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def describe_metadata_model(
        self,
        x_amz_target: XAmzTargetDescribeMetadataModelOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeMetadataModelErrorBody]:
        """Gets detailed information about the specified metadata model, including its definition and corresponding
        converted objects in the target database if applicable. Required permissions: dms:DescribeMetadataModel. For
        more information, see Actions, resources, and condition keys for Database Migration Service.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeMetadataModel"),
            headers=[
                param[XAmzTargetDescribeMetadataModelOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_metadata_model_error_mapper,
            request_options=request_options,
        )

    async def describe_metadata_model_children(
        self,
        x_amz_target: XAmzTargetDescribeMetadataModelChildrenOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeMetadataModelChildrenErrorBody]:
        """Gets a list of child metadata models for the specified metadata model in the database hierarchy. Required
        permissions: dms:DescribeMetadataModelChildren. For more information, see Actions, resources, and condition keys
        for Database Migration Service.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeMetadataModelChildren"),
            headers=[
                param[XAmzTargetDescribeMetadataModelChildrenOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_metadata_model_children_error_mapper,
            request_options=request_options,
        )

    async def describe_metadata_model_exports_as_script(
        self,
        x_amz_target: XAmzTargetDescribeMetadataModelExportsAsScriptOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeMetadataModelExportsAsScriptErrorBody]:
        """Returns a paginated list of metadata model export requests for a migration project, initiated by
        StartMetadataModelExportAsScript. Required permissions: dms:ListMetadataModelExports. For more information, see
        Actions, resources, and condition keys for Database Migration Service.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeMetadataModelExportsAsScript"),
            headers=[
                param[XAmzTargetDescribeMetadataModelExportsAsScriptOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_metadata_model_exports_as_script_error_mapper,
            request_options=request_options,
        )

    async def describe_metadata_model_exports_to_target(
        self,
        x_amz_target: XAmzTargetDescribeMetadataModelExportsToTargetOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeMetadataModelExportsToTargetErrorBody]:
        """Returns a paginated list of metadata model export requests for a migration project, initiated by
        StartMetadataModelExportToTarget. Required permissions: dms:ListMetadataModelExports. For more information, see
        Actions, resources, and condition keys for Database Migration Service.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeMetadataModelExportsToTarget"),
            headers=[
                param[XAmzTargetDescribeMetadataModelExportsToTargetOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_metadata_model_exports_to_target_error_mapper,
            request_options=request_options,
        )

    async def describe_metadata_model_imports(
        self,
        x_amz_target: XAmzTargetDescribeMetadataModelImportsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeMetadataModelImportsErrorBody]:
        """Returns a paginated list of metadata model import requests for a migration project, initiated by
        StartMetadataModelImport. Required permissions: dms:DescribeMetadataModelImports. For more information, see
        Actions, resources, and condition keys for Database Migration Service.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeMetadataModelImports"),
            headers=[
                param[XAmzTargetDescribeMetadataModelImportsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_metadata_model_imports_error_mapper,
            request_options=request_options,
        )

    async def describe_replication_table_statistics(
        self,
        x_amz_target: XAmzTargetDescribeReplicationTableStatisticsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeReplicationTableStatisticsErrorBody]:
        """Returns table and schema statistics for one or more provisioned replications that use a given DMS Serverless
        replication configuration.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeReplicationTableStatistics"),
            headers=[
                param[XAmzTargetDescribeReplicationTableStatisticsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_replication_table_statistics_error_mapper,
            request_options=request_options,
        )

    async def get_target_selection_rules(
        self,
        x_amz_target: XAmzTargetGetTargetSelectionRulesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetTargetSelectionRulesErrorBody]:
        """Converts source selection rules into their target counterparts for schema conversion operations. Required
        permissions: dms:GetTargetSelectionRules. For more information, see Actions, resources, and condition keys for
        Database Migration Service.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetTargetSelectionRules"),
            headers=[
                param[XAmzTargetGetTargetSelectionRulesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_target_selection_rules_error_mapper,
            request_options=request_options,
        )

    async def modify_conversion_configuration(
        self,
        x_amz_target: XAmzTargetModifyConversionConfigurationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ModifyConversionConfigurationErrorBody]:
        """Modifies the specified schema conversion configuration using the provided parameters. Required permissions:
        dms:UpdateConversionConfiguration. For more information, see Actions, resources, and condition keys for Database
        Migration Service.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ModifyConversionConfiguration"),
            headers=[
                param[XAmzTargetModifyConversionConfigurationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=modify_conversion_configuration_error_mapper,
            request_options=request_options,
        )

    async def move_replication_task2(
        self,
        x_amz_target: XAmzTargetMoveReplicationTaskOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, MoveReplicationTask2ErrorBody]:
        """Moves a replication task from its current replication instance to a different target replication instance
        using the specified parameters. The target replication instance must be created with the same or later DMS
        version as the current replication instance.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#MoveReplicationTask"),
            headers=[
                param[XAmzTargetMoveReplicationTaskOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=move_replication_task2_error_mapper,
            request_options=request_options,
        )

    async def reboot_replication_instance2(
        self,
        x_amz_target: XAmzTargetRebootReplicationInstanceOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RebootReplicationInstance2ErrorBody]:
        """Reboots a replication instance. Rebooting results in a momentary outage, until the replication instance
        becomes available again.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#RebootReplicationInstance"),
            headers=[
                param[XAmzTargetRebootReplicationInstanceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=reboot_replication_instance2_error_mapper,
            request_options=request_options,
        )

    async def refresh_schemas2(
        self, x_amz_target: XAmzTargetRefreshSchemasOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, RefreshSchemas2ErrorBody]:
        """Populates the schema for the specified endpoint. This is an asynchronous operation and can take several
        minutes. You can check the status of this operation by calling the DescribeRefreshSchemasStatus operation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#RefreshSchemas"),
            headers=[
                param[XAmzTargetRefreshSchemasOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=refresh_schemas2_error_mapper,
            request_options=request_options,
        )

    async def reload_replication_tables(
        self,
        x_amz_target: XAmzTargetReloadReplicationTablesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ReloadReplicationTablesErrorBody]:
        """Reloads the target database table with the source data for a given DMS Serverless replication configuration.
        You can only use this operation with a task in the RUNNING state, otherwise the service will throw an
        InvalidResourceStateFault exception.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ReloadReplicationTables"),
            headers=[
                param[XAmzTargetReloadReplicationTablesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=reload_replication_tables_error_mapper,
            request_options=request_options,
        )

    async def reload_tables2(
        self, x_amz_target: XAmzTargetReloadTablesOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ReloadTables2ErrorBody]:
        """Reloads the target database table with the source data. You can only use this operation with a task in the
        RUNNING state, otherwise the service will throw an InvalidResourceStateFault exception.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ReloadTables"),
            headers=[
                param[XAmzTargetReloadTablesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=reload_tables2_error_mapper,
            request_options=request_options,
        )

    async def start_extension_pack_association(
        self,
        x_amz_target: XAmzTargetStartExtensionPackAssociationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, StartExtensionPackAssociationErrorBody]:
        """Queues the installation of the extension pack on your target database. If other requests created by Start*
        operations are already in the migration project's queue, the installation begins after they complete. This
        operation requires a non-virtual target data provider. If the extension pack already exists, the operation
        reinstalls it. To ensure compatibility, reconvert your database objects if the version has changed since your
        last conversion. For more information, see Using extension packs in DMS Schema Conversion. To check the status
        of the request, call DescribeExtensionPackAssociations using the returned RequestIdentifier as a filter.
        Required permissions: dms:AssociateExtensionPack. For more information, see Actions, resources, and condition
        keys for Database Migration Service.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#StartExtensionPackAssociation"),
            headers=[
                param[XAmzTargetStartExtensionPackAssociationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=start_extension_pack_association_error_mapper,
            request_options=request_options,
        )

    async def start_metadata_model_export_as_script(
        self,
        x_amz_target: XAmzTargetStartMetadataModelExportAsScriptOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, StartMetadataModelExportAsScriptErrorBody]:
        """Queues an export of metadata models (database objects such as tables, views, and procedures) as a data
        definition language (DDL) script. The script is stored as a ZIP archive in the Amazon S3 bucket associated with
        the migration project. If other requests created by Start* operations are already in the migration project's
        queue, the export begins after they complete. When exporting from the target metadata tree, the export applies
        only to metadata models created by conversion. Metadata models imported from the database are skipped. To check
        the status of the export request, call DescribeMetadataModelExportsAsScript using the returned RequestIdentifier
        as a filter. Required permissions: dms:StartMetadataModelExportAsScripts. For more information, see Actions,
        resources, and condition keys for Database Migration Service.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#StartMetadataModelExportAsScript"),
            headers=[
                param[XAmzTargetStartMetadataModelExportAsScriptOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=start_metadata_model_export_as_script_error_mapper,
            request_options=request_options,
        )

    async def start_metadata_model_export_to_target(
        self,
        x_amz_target: XAmzTargetStartMetadataModelExportToTargetOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, StartMetadataModelExportToTargetErrorBody]:
        """Queues an export of the selected converted metadata models (database objects such as tables, views, and
        procedures) to your target database. If other requests created by Start* operations are already in the migration
        project's queue, the export begins after they complete. This operation requires a non-virtual target data
        provider. The export applies only metadata models created by conversion. Metadata models imported from the
        database are skipped. If objects with the same name already exist on the target database, the export overwrites
        them. The operation installs the extension pack on the target database. For more information, see Using
        extension packs in DMS Schema Conversion. To check the status of the export request, call
        DescribeMetadataModelExportsToTarget using the returned RequestIdentifier as a filter. Required permissions:
        dms:StartMetadataModelExportToTarget. For more information, see Actions, resources, and condition keys for
        Database Migration Service.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#StartMetadataModelExportToTarget"),
            headers=[
                param[XAmzTargetStartMetadataModelExportToTargetOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=start_metadata_model_export_to_target_error_mapper,
            request_options=request_options,
        )

    async def start_metadata_model_import(
        self,
        x_amz_target: XAmzTargetStartMetadataModelImportOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, StartMetadataModelImportErrorBody]:
        """Queues an import of metadata models (database objects such as tables, views, and procedures) from your data
        provider into the metadata tree. If other requests created by Start* operations are already in the migration
        project's queue, the import begins after they complete. To check the status of the import request, call
        DescribeMetadataModelImports using the returned RequestIdentifier as a filter. Required permissions:
        dms:StartMetadataModelImport. For more information, see Actions, resources, and condition keys for Database
        Migration Service.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#StartMetadataModelImport"),
            headers=[
                param[XAmzTargetStartMetadataModelImportOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=start_metadata_model_import_error_mapper,
            request_options=request_options,
        )
