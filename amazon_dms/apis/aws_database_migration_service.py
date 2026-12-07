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
from ..errors.add_tags_to_resource_error import AddTagsToResourceErrorBody, add_tags_to_resource_error_mapper
from ..errors.apply_pending_maintenance_action_error import (
    ApplyPendingMaintenanceActionErrorBody,
    apply_pending_maintenance_action_error_mapper,
)
from ..errors.batch_start_recommendations_error import (
    BatchStartRecommendationsErrorBody,
    batch_start_recommendations_error_mapper,
)
from ..errors.cancel_replication_task_assessment_run_error import (
    CancelReplicationTaskAssessmentRunErrorBody,
    cancel_replication_task_assessment_run_error_mapper,
)
from ..errors.create_endpoint_error import CreateEndpointErrorBody, create_endpoint_error_mapper
from ..errors.create_event_subscription_error import (
    CreateEventSubscriptionErrorBody,
    create_event_subscription_error_mapper,
)
from ..errors.create_fleet_advisor_collector_error import (
    CreateFleetAdvisorCollectorErrorBody,
    create_fleet_advisor_collector_error_mapper,
)
from ..errors.create_replication_instance_error import (
    CreateReplicationInstanceErrorBody,
    create_replication_instance_error_mapper,
)
from ..errors.create_replication_subnet_group_error import (
    CreateReplicationSubnetGroupErrorBody,
    create_replication_subnet_group_error_mapper,
)
from ..errors.create_replication_task_error import CreateReplicationTaskErrorBody, create_replication_task_error_mapper
from ..errors.delete_certificate_error import DeleteCertificateErrorBody, delete_certificate_error_mapper
from ..errors.delete_connection_error import DeleteConnectionErrorBody, delete_connection_error_mapper
from ..errors.delete_endpoint_error import DeleteEndpointErrorBody, delete_endpoint_error_mapper
from ..errors.delete_event_subscription_error import (
    DeleteEventSubscriptionErrorBody,
    delete_event_subscription_error_mapper,
)
from ..errors.delete_fleet_advisor_collector_error import (
    DeleteFleetAdvisorCollectorErrorBody,
    delete_fleet_advisor_collector_error_mapper,
)
from ..errors.delete_fleet_advisor_databases_error import (
    DeleteFleetAdvisorDatabasesErrorBody,
    delete_fleet_advisor_databases_error_mapper,
)
from ..errors.delete_replication_instance_error import (
    DeleteReplicationInstanceErrorBody,
    delete_replication_instance_error_mapper,
)
from ..errors.delete_replication_subnet_group_error import (
    DeleteReplicationSubnetGroupErrorBody,
    delete_replication_subnet_group_error_mapper,
)
from ..errors.delete_replication_task_assessment_run_error import (
    DeleteReplicationTaskAssessmentRunErrorBody,
    delete_replication_task_assessment_run_error_mapper,
)
from ..errors.delete_replication_task_error import DeleteReplicationTaskErrorBody, delete_replication_task_error_mapper
from ..errors.describe_applicable_individual_assessments_error import (
    DescribeApplicableIndividualAssessmentsErrorBody,
    describe_applicable_individual_assessments_error_mapper,
)
from ..errors.describe_certificates_error import DescribeCertificatesErrorBody, describe_certificates_error_mapper
from ..errors.describe_connections_error import DescribeConnectionsErrorBody, describe_connections_error_mapper
from ..errors.describe_endpoints_error import DescribeEndpointsErrorBody, describe_endpoints_error_mapper
from ..errors.describe_event_subscriptions_error import (
    DescribeEventSubscriptionsErrorBody,
    describe_event_subscriptions_error_mapper,
)
from ..errors.describe_fleet_advisor_collectors_error import (
    DescribeFleetAdvisorCollectorsErrorBody,
    describe_fleet_advisor_collectors_error_mapper,
)
from ..errors.describe_fleet_advisor_databases_error import (
    DescribeFleetAdvisorDatabasesErrorBody,
    describe_fleet_advisor_databases_error_mapper,
)
from ..errors.describe_fleet_advisor_lsa_analysis_error import (
    DescribeFleetAdvisorLsaAnalysisErrorBody,
    describe_fleet_advisor_lsa_analysis_error_mapper,
)
from ..errors.describe_fleet_advisor_schema_object_summary_error import (
    DescribeFleetAdvisorSchemaObjectSummaryErrorBody,
    describe_fleet_advisor_schema_object_summary_error_mapper,
)
from ..errors.describe_fleet_advisor_schemas_error import (
    DescribeFleetAdvisorSchemasErrorBody,
    describe_fleet_advisor_schemas_error_mapper,
)
from ..errors.describe_pending_maintenance_actions_error import (
    DescribePendingMaintenanceActionsErrorBody,
    describe_pending_maintenance_actions_error_mapper,
)
from ..errors.describe_recommendation_limitations_error import (
    DescribeRecommendationLimitationsErrorBody,
    describe_recommendation_limitations_error_mapper,
)
from ..errors.describe_recommendations_error import (
    DescribeRecommendationsErrorBody,
    describe_recommendations_error_mapper,
)
from ..errors.describe_refresh_schemas_status_error import (
    DescribeRefreshSchemasStatusErrorBody,
    describe_refresh_schemas_status_error_mapper,
)
from ..errors.describe_replication_instance_task_logs_error import (
    DescribeReplicationInstanceTaskLogsErrorBody,
    describe_replication_instance_task_logs_error_mapper,
)
from ..errors.describe_replication_instances_error import (
    DescribeReplicationInstancesErrorBody,
    describe_replication_instances_error_mapper,
)
from ..errors.describe_replication_subnet_groups_error import (
    DescribeReplicationSubnetGroupsErrorBody,
    describe_replication_subnet_groups_error_mapper,
)
from ..errors.describe_replication_task_assessment_results_error import (
    DescribeReplicationTaskAssessmentResultsErrorBody,
    describe_replication_task_assessment_results_error_mapper,
)
from ..errors.describe_replication_task_assessment_runs_error import (
    DescribeReplicationTaskAssessmentRunsErrorBody,
    describe_replication_task_assessment_runs_error_mapper,
)
from ..errors.describe_replication_task_individual_assessments_error import (
    DescribeReplicationTaskIndividualAssessmentsErrorBody,
    describe_replication_task_individual_assessments_error_mapper,
)
from ..errors.describe_replication_tasks_error import (
    DescribeReplicationTasksErrorBody,
    describe_replication_tasks_error_mapper,
)
from ..errors.describe_schemas_error import DescribeSchemasErrorBody, describe_schemas_error_mapper
from ..errors.describe_table_statistics_error import (
    DescribeTableStatisticsErrorBody,
    describe_table_statistics_error_mapper,
)
from ..errors.import_certificate_error import ImportCertificateErrorBody, import_certificate_error_mapper
from ..errors.list_tags_for_resource_error import ListTagsForResourceErrorBody, list_tags_for_resource_error_mapper
from ..errors.modify_endpoint_error import ModifyEndpointErrorBody, modify_endpoint_error_mapper
from ..errors.modify_event_subscription_error import (
    ModifyEventSubscriptionErrorBody,
    modify_event_subscription_error_mapper,
)
from ..errors.modify_replication_instance_error import (
    ModifyReplicationInstanceErrorBody,
    modify_replication_instance_error_mapper,
)
from ..errors.modify_replication_subnet_group_error import (
    ModifyReplicationSubnetGroupErrorBody,
    modify_replication_subnet_group_error_mapper,
)
from ..errors.modify_replication_task_error import ModifyReplicationTaskErrorBody, modify_replication_task_error_mapper
from ..errors.move_replication_task_error import MoveReplicationTaskErrorBody, move_replication_task_error_mapper
from ..errors.reboot_replication_instance_error import (
    RebootReplicationInstanceErrorBody,
    reboot_replication_instance_error_mapper,
)
from ..errors.refresh_schemas_error import RefreshSchemasErrorBody, refresh_schemas_error_mapper
from ..errors.reload_tables_error import ReloadTablesErrorBody, reload_tables_error_mapper
from ..errors.remove_tags_from_resource_error import (
    RemoveTagsFromResourceErrorBody,
    remove_tags_from_resource_error_mapper,
)
from ..errors.run_fleet_advisor_lsa_analysis_error import (
    RunFleetAdvisorLsaAnalysisErrorBody,
    run_fleet_advisor_lsa_analysis_error_mapper,
)
from ..errors.start_recommendations_error import StartRecommendationsErrorBody, start_recommendations_error_mapper
from ..errors.start_replication_task_assessment_error import (
    StartReplicationTaskAssessmentErrorBody,
    start_replication_task_assessment_error_mapper,
)
from ..errors.start_replication_task_assessment_run_error import (
    StartReplicationTaskAssessmentRunErrorBody,
    start_replication_task_assessment_run_error_mapper,
)
from ..errors.start_replication_task_error import StartReplicationTaskErrorBody, start_replication_task_error_mapper
from ..errors.stop_replication_task_error import StopReplicationTaskErrorBody, stop_replication_task_error_mapper
from ..errors.test_connection_error import TestConnectionErrorBody, test_connection_error_mapper
from ..errors.update_subscriptions_to_event_bridge_error import (
    UpdateSubscriptionsToEventBridgeErrorBody,
    update_subscriptions_to_event_bridge_error_mapper,
)
from ..models.enums.x_amz_target import XAmzTargetOrStr
from ..models.enums.x_amz_target_apply_pending_maintenance_action import XAmzTargetApplyPendingMaintenanceActionOrStr
from ..models.enums.x_amz_target_batch_start_recommendations import XAmzTargetBatchStartRecommendationsOrStr
from ..models.enums.x_amz_target_cancel_replication_task_assessment_run import (
    XAmzTargetCancelReplicationTaskAssessmentRunOrStr,
)
from ..models.enums.x_amz_target_create_endpoint import XAmzTargetCreateEndpointOrStr
from ..models.enums.x_amz_target_create_event_subscription import XAmzTargetCreateEventSubscriptionOrStr
from ..models.enums.x_amz_target_create_fleet_advisor_collector import XAmzTargetCreateFleetAdvisorCollectorOrStr
from ..models.enums.x_amz_target_create_replication_instance import XAmzTargetCreateReplicationInstanceOrStr
from ..models.enums.x_amz_target_create_replication_subnet_group import XAmzTargetCreateReplicationSubnetGroupOrStr
from ..models.enums.x_amz_target_create_replication_task import XAmzTargetCreateReplicationTaskOrStr
from ..models.enums.x_amz_target_delete_certificate import XAmzTargetDeleteCertificateOrStr
from ..models.enums.x_amz_target_delete_connection import XAmzTargetDeleteConnectionOrStr
from ..models.enums.x_amz_target_delete_endpoint import XAmzTargetDeleteEndpointOrStr
from ..models.enums.x_amz_target_delete_event_subscription import XAmzTargetDeleteEventSubscriptionOrStr
from ..models.enums.x_amz_target_delete_fleet_advisor_collector import XAmzTargetDeleteFleetAdvisorCollectorOrStr
from ..models.enums.x_amz_target_delete_fleet_advisor_databases import XAmzTargetDeleteFleetAdvisorDatabasesOrStr
from ..models.enums.x_amz_target_delete_replication_instance import XAmzTargetDeleteReplicationInstanceOrStr
from ..models.enums.x_amz_target_delete_replication_subnet_group import XAmzTargetDeleteReplicationSubnetGroupOrStr
from ..models.enums.x_amz_target_delete_replication_task import XAmzTargetDeleteReplicationTaskOrStr
from ..models.enums.x_amz_target_delete_replication_task_assessment_run import (
    XAmzTargetDeleteReplicationTaskAssessmentRunOrStr,
)
from ..models.enums.x_amz_target_describe_account_attributes import XAmzTargetDescribeAccountAttributesOrStr
from ..models.enums.x_amz_target_describe_applicable_individual_assessments import (
    XAmzTargetDescribeApplicableIndividualAssessmentsOrStr,
)
from ..models.enums.x_amz_target_describe_certificates import XAmzTargetDescribeCertificatesOrStr
from ..models.enums.x_amz_target_describe_connections import XAmzTargetDescribeConnectionsOrStr
from ..models.enums.x_amz_target_describe_endpoint_settings import XAmzTargetDescribeEndpointSettingsOrStr
from ..models.enums.x_amz_target_describe_endpoint_types import XAmzTargetDescribeEndpointTypesOrStr
from ..models.enums.x_amz_target_describe_endpoints import XAmzTargetDescribeEndpointsOrStr
from ..models.enums.x_amz_target_describe_event_categories import XAmzTargetDescribeEventCategoriesOrStr
from ..models.enums.x_amz_target_describe_event_subscriptions import XAmzTargetDescribeEventSubscriptionsOrStr
from ..models.enums.x_amz_target_describe_events import XAmzTargetDescribeEventsOrStr
from ..models.enums.x_amz_target_describe_fleet_advisor_collectors import XAmzTargetDescribeFleetAdvisorCollectorsOrStr
from ..models.enums.x_amz_target_describe_fleet_advisor_databases import XAmzTargetDescribeFleetAdvisorDatabasesOrStr
from ..models.enums.x_amz_target_describe_fleet_advisor_lsa_analysis import (
    XAmzTargetDescribeFleetAdvisorLsaAnalysisOrStr,
)
from ..models.enums.x_amz_target_describe_fleet_advisor_schema_object_summary import (
    XAmzTargetDescribeFleetAdvisorSchemaObjectSummaryOrStr,
)
from ..models.enums.x_amz_target_describe_fleet_advisor_schemas import XAmzTargetDescribeFleetAdvisorSchemasOrStr
from ..models.enums.x_amz_target_describe_orderable_replication_instances import (
    XAmzTargetDescribeOrderableReplicationInstancesOrStr,
)
from ..models.enums.x_amz_target_describe_pending_maintenance_actions import (
    XAmzTargetDescribePendingMaintenanceActionsOrStr,
)
from ..models.enums.x_amz_target_describe_recommendation_limitations import (
    XAmzTargetDescribeRecommendationLimitationsOrStr,
)
from ..models.enums.x_amz_target_describe_recommendations import XAmzTargetDescribeRecommendationsOrStr
from ..models.enums.x_amz_target_describe_refresh_schemas_status import XAmzTargetDescribeRefreshSchemasStatusOrStr
from ..models.enums.x_amz_target_describe_replication_instance_task_logs import (
    XAmzTargetDescribeReplicationInstanceTaskLogsOrStr,
)
from ..models.enums.x_amz_target_describe_replication_instances import XAmzTargetDescribeReplicationInstancesOrStr
from ..models.enums.x_amz_target_describe_replication_subnet_groups import (
    XAmzTargetDescribeReplicationSubnetGroupsOrStr,
)
from ..models.enums.x_amz_target_describe_replication_task_assessment_results import (
    XAmzTargetDescribeReplicationTaskAssessmentResultsOrStr,
)
from ..models.enums.x_amz_target_describe_replication_task_assessment_runs import (
    XAmzTargetDescribeReplicationTaskAssessmentRunsOrStr,
)
from ..models.enums.x_amz_target_describe_replication_task_individual_assessments import (
    XAmzTargetDescribeReplicationTaskIndividualAssessmentsOrStr,
)
from ..models.enums.x_amz_target_describe_replication_tasks import XAmzTargetDescribeReplicationTasksOrStr
from ..models.enums.x_amz_target_describe_schemas import XAmzTargetDescribeSchemasOrStr
from ..models.enums.x_amz_target_describe_table_statistics import XAmzTargetDescribeTableStatisticsOrStr
from ..models.enums.x_amz_target_import_certificate import XAmzTargetImportCertificateOrStr
from ..models.enums.x_amz_target_list_tags_for_resource import XAmzTargetListTagsForResourceOrStr
from ..models.enums.x_amz_target_modify_endpoint import XAmzTargetModifyEndpointOrStr
from ..models.enums.x_amz_target_modify_event_subscription import XAmzTargetModifyEventSubscriptionOrStr
from ..models.enums.x_amz_target_modify_replication_instance import XAmzTargetModifyReplicationInstanceOrStr
from ..models.enums.x_amz_target_modify_replication_subnet_group import XAmzTargetModifyReplicationSubnetGroupOrStr
from ..models.enums.x_amz_target_modify_replication_task import XAmzTargetModifyReplicationTaskOrStr
from ..models.enums.x_amz_target_move_replication_task import XAmzTargetMoveReplicationTaskOrStr
from ..models.enums.x_amz_target_reboot_replication_instance import XAmzTargetRebootReplicationInstanceOrStr
from ..models.enums.x_amz_target_refresh_schemas import XAmzTargetRefreshSchemasOrStr
from ..models.enums.x_amz_target_reload_tables import XAmzTargetReloadTablesOrStr
from ..models.enums.x_amz_target_remove_tags_from_resource import XAmzTargetRemoveTagsFromResourceOrStr
from ..models.enums.x_amz_target_run_fleet_advisor_lsa_analysis import XAmzTargetRunFleetAdvisorLsaAnalysisOrStr
from ..models.enums.x_amz_target_start_recommendations import XAmzTargetStartRecommendationsOrStr
from ..models.enums.x_amz_target_start_replication_task import XAmzTargetStartReplicationTaskOrStr
from ..models.enums.x_amz_target_start_replication_task_assessment import XAmzTargetStartReplicationTaskAssessmentOrStr
from ..models.enums.x_amz_target_start_replication_task_assessment_run import (
    XAmzTargetStartReplicationTaskAssessmentRunOrStr,
)
from ..models.enums.x_amz_target_stop_replication_task import XAmzTargetStopReplicationTaskOrStr
from ..models.enums.x_amz_target_test_connection import XAmzTargetTestConnectionOrStr
from ..models.enums.x_amz_target_update_subscriptions_to_event_bridge import (
    XAmzTargetUpdateSubscriptionsToEventBridgeOrStr,
)
from ..server.server import Server


class AwsDatabaseMigrationService:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = AwsDatabaseMigrationServiceWithRawResponse(client, server, auth)

    def add_tags_to_resource(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Adds metadata tags to an DMS resource, including replication instance, endpoint, subnet group, and migration
        task. These tags can also be used with cost allocation reporting to track cost associated with DMS resources, or
        used in a Condition statement in an IAM policy for DMS. For more information, see Tag data type description.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidResourceStateFault; ResourceNotFoundFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.add_tags_to_resource(x_amz_target, request_options=request_options))

    def apply_pending_maintenance_action(
        self,
        x_amz_target: XAmzTargetApplyPendingMaintenanceActionOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Applies a pending maintenance action to a resource (for example, to a replication instance).

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundFault ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.apply_pending_maintenance_action(x_amz_target, request_options=request_options)
        )

    def batch_start_recommendations(
        self,
        x_amz_target: XAmzTargetBatchStartRecommendationsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """End of support notice: On May 20, 2026, Amazon Web Services will end support for Amazon Web Services DMS
        Fleet Advisor;. After May 20, 2026, you will no longer be able to access the Amazon Web Services DMS Fleet
        Advisor; console or Amazon Web Services DMS Fleet Advisor; resources. For more information, see Amazon Web
        Services DMS Fleet Advisor end of support. Starts the analysis of up to 20 source databases to recommend target
        engines for each source database. This is a batch version of StartRecommendations. The result of analysis of
        each source database is reported individually in the response. Because the batch request can result in a
        combination of successful and unsuccessful actions, you should check for batch errors even when the call returns
        an HTTP status code of 200.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedFault; InvalidResourceStateFault; ResourceNotFoundFault ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.batch_start_recommendations(x_amz_target, request_options=request_options)
        )

    def cancel_replication_task_assessment_run(
        self,
        x_amz_target: XAmzTargetCancelReplicationTaskAssessmentRunOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Cancels a single premigration assessment run. This operation prevents any individual assessments from running
        if they haven't started running. It also attempts to cancel any individual assessments that are currently
        running.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedFault; InvalidResourceStateFault; ResourceNotFoundFault ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.cancel_replication_task_assessment_run(
                x_amz_target, request_options=request_options
            ),
        )

    def create_endpoint(
        self, x_amz_target: XAmzTargetCreateEndpointOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Creates an endpoint using the provided settings. For a MySQL source or target endpoint, don't explicitly
        specify the database using the DatabaseName request parameter on the CreateEndpoint API call. Specifying
        DatabaseName when you create a MySQL endpoint replicates all the task tables to this single database. For MySQL
        endpoints, you specify the database only when you specify the schema in the table-mapping rules of the DMS task.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedFault; InvalidResourceStateFault; KMSKeyNotAccessibleFault;
                ResourceAlreadyExistsFault; ResourceNotFoundFault; ResourceQuotaExceededFault; S3AccessDeniedFault
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_endpoint(x_amz_target, request_options=request_options))

    def create_event_subscription(
        self,
        x_amz_target: XAmzTargetCreateEventSubscriptionOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates an DMS event notification subscription. You can specify the type of source (SourceType) you want to
        be notified of, provide a list of DMS source IDs (SourceIds) that triggers the events, and provide a list of
        event categories (EventCategories) for events you want to be notified of. If you specify both the SourceType and
        SourceIds, such as SourceType = replication-instance and SourceIdentifier = my-replinstance, you will be
        notified of all the replication instance events for the specified source. If you specify a SourceType but don't
        specify a SourceIdentifier, you receive notice of the events for that source type for all your DMS sources. If
        you don't specify either SourceType nor SourceIdentifier, you will be notified of events generated from all DMS
        sources belonging to your customer account. For more information about DMS events, see Working with Events and
        Notifications in the Database Migration Service User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: KMSAccessDeniedFault; KMSDisabledFault; KMSInvalidStateFault; KMSNotFoundFault;
                KMSThrottlingFault; ResourceAlreadyExistsFault; ResourceNotFoundFault; ResourceQuotaExceededFault;
                SNSInvalidTopicFault; SNSNoAuthorizationFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_event_subscription(x_amz_target, request_options=request_options))

    def create_fleet_advisor_collector(
        self,
        x_amz_target: XAmzTargetCreateFleetAdvisorCollectorOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """End of support notice: On May 20, 2026, Amazon Web Services will end support for Amazon Web Services DMS
        Fleet Advisor;. After May 20, 2026, you will no longer be able to access the Amazon Web Services DMS Fleet
        Advisor; console or Amazon Web Services DMS Fleet Advisor; resources. For more information, see Amazon Web
        Services DMS Fleet Advisor end of support. Creates a Fleet Advisor collector using the specified parameters.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedFault; InvalidResourceStateFault; ResourceQuotaExceededFault; S3AccessDeniedFault;
                S3ResourceNotFoundFault ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.create_fleet_advisor_collector(x_amz_target, request_options=request_options)
        )

    def create_replication_instance(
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
            self._with_raw_response.create_replication_instance(x_amz_target, request_options=request_options)
        )

    def create_replication_subnet_group(
        self,
        x_amz_target: XAmzTargetCreateReplicationSubnetGroupOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a replication subnet group given a list of the subnet IDs in a VPC. The VPC needs to have at least
        one subnet in at least two availability zones in the Amazon Web Services Region, otherwise the service will
        throw a ReplicationSubnetGroupDoesNotCoverEnoughAZs exception. If a replication subnet group exists in your
        Amazon Web Services account, the CreateReplicationSubnetGroup action returns the following error message: The
        Replication Subnet Group already exists. In this case, delete the existing replication subnet group. To do so,
        use the DeleteReplicationSubnetGroup action. Optionally, choose Subnet groups in the DMS console, then choose
        your subnet group. Next, choose Delete from Actions.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedFault; InvalidSubnet; ReplicationSubnetGroupDoesNotCoverEnoughAZs;
                ResourceAlreadyExistsFault; ResourceNotFoundFault; ResourceQuotaExceededFault ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.create_replication_subnet_group(x_amz_target, request_options=request_options)
        )

    def create_replication_task(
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
        return unwrap(self._with_raw_response.create_replication_task(x_amz_target, request_options=request_options))

    def delete_certificate(
        self, x_amz_target: XAmzTargetDeleteCertificateOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes the specified certificate.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidResourceStateFault; ResourceNotFoundFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_certificate(x_amz_target, request_options=request_options))

    def delete_connection(
        self, x_amz_target: XAmzTargetDeleteConnectionOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes the connection between a replication instance and an endpoint.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedFault; InvalidResourceStateFault; ResourceNotFoundFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_connection(x_amz_target, request_options=request_options))

    def delete_endpoint(
        self, x_amz_target: XAmzTargetDeleteEndpointOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes the specified endpoint. All tasks associated with the endpoint must be deleted before you can delete
        the endpoint.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidResourceStateFault; ResourceNotFoundFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_endpoint(x_amz_target, request_options=request_options))

    def delete_event_subscription(
        self,
        x_amz_target: XAmzTargetDeleteEventSubscriptionOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes an DMS event subscription.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedFault; InvalidResourceStateFault; ResourceNotFoundFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_event_subscription(x_amz_target, request_options=request_options))

    def delete_fleet_advisor_collector(
        self,
        x_amz_target: XAmzTargetDeleteFleetAdvisorCollectorOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """End of support notice: On May 20, 2026, Amazon Web Services will end support for Amazon Web Services DMS
        Fleet Advisor;. After May 20, 2026, you will no longer be able to access the Amazon Web Services DMS Fleet
        Advisor; console or Amazon Web Services DMS Fleet Advisor; resources. For more information, see Amazon Web
        Services DMS Fleet Advisor end of support. Deletes the specified Fleet Advisor collector.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedFault; InvalidResourceStateFault CollectorNotFoundFault ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.delete_fleet_advisor_collector(x_amz_target, request_options=request_options)
        )

    def delete_fleet_advisor_databases(
        self,
        x_amz_target: XAmzTargetDeleteFleetAdvisorDatabasesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """End of support notice: On May 20, 2026, Amazon Web Services will end support for Amazon Web Services DMS
        Fleet Advisor;. After May 20, 2026, you will no longer be able to access the Amazon Web Services DMS Fleet
        Advisor; console or Amazon Web Services DMS Fleet Advisor; resources. For more information, see Amazon Web
        Services DMS Fleet Advisor end of support. Deletes the specified Fleet Advisor collector databases.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedFault; InvalidOperationFault; ResourceNotFoundFault ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.delete_fleet_advisor_databases(x_amz_target, request_options=request_options)
        )

    def delete_replication_instance(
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
            self._with_raw_response.delete_replication_instance(x_amz_target, request_options=request_options)
        )

    def delete_replication_subnet_group(
        self,
        x_amz_target: XAmzTargetDeleteReplicationSubnetGroupOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a subnet group.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedFault; InvalidResourceStateFault; ResourceNotFoundFault ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.delete_replication_subnet_group(x_amz_target, request_options=request_options)
        )

    def delete_replication_task(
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
        return unwrap(self._with_raw_response.delete_replication_task(x_amz_target, request_options=request_options))

    def delete_replication_task_assessment_run(
        self,
        x_amz_target: XAmzTargetDeleteReplicationTaskAssessmentRunOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the record of a single premigration assessment run. This operation removes all metadata that DMS
        maintains about this assessment run. However, the operation leaves untouched all information about this
        assessment run that is stored in your Amazon S3 bucket.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedFault; InvalidResourceStateFault; ResourceNotFoundFault ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.delete_replication_task_assessment_run(
                x_amz_target, request_options=request_options
            ),
        )

    def describe_account_attributes(
        self,
        x_amz_target: XAmzTargetDescribeAccountAttributesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Lists all of the DMS attributes for a customer account. These attributes include DMS quotas for the account
        and a unique account identifier in a particular DMS region. DMS quotas include a list of resource quotas
        supported by the account, such as the number of replication instances allowed. The description for each resource
        quota, includes the quota name, current usage toward that quota, and the quota's maximum value. DMS uses the
        unique account identifier to name each artifact used by DMS in the given region. This command does not take any
        parameters.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_account_attributes(x_amz_target, request_options=request_options)
        )

    def describe_applicable_individual_assessments(
        self,
        x_amz_target: XAmzTargetDescribeApplicableIndividualAssessmentsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Provides a list of individual assessments that you can specify for a new premigration assessment run, given
        one or more parameters. If you specify an existing migration task, this operation provides the default
        individual assessments you can specify for that task. Otherwise, the specified parameters model elements of a
        possible migration task on which to base a premigration assessment run. To use these migration task modeling
        parameters, you must specify an existing replication instance, a source database engine, a target database
        engine, and a migration type. This combination of parameters potentially limits the default individual
        assessments available for an assessment run created for a corresponding migration task. If you specify no
        parameters, this operation provides a list of all possible individual assessments that you can specify for an
        assessment run. If you specify any one of the task modeling parameters, you must specify all of them or the
        operation cannot provide a list of individual assessments. The only parameter that you can specify alone is for
        an existing migration task. The specified task definition then determines the default list of individual
        assessments that yo

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedFault; InvalidResourceStateFault; ResourceNotFoundFault ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_applicable_individual_assessments(
                x_amz_target, request_options=request_options
            ),
        )

    def describe_certificates(
        self, x_amz_target: XAmzTargetDescribeCertificatesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Provides a description of the certificate.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_certificates(x_amz_target, request_options=request_options))

    def describe_connections(
        self, x_amz_target: XAmzTargetDescribeConnectionsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Describes the status of the connections that have been made between the replication instance and an endpoint.
        Connections are created when you test an endpoint.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_connections(x_amz_target, request_options=request_options))

    def describe_endpoint_settings(
        self,
        x_amz_target: XAmzTargetDescribeEndpointSettingsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns information about the possible endpoint settings available when you create an endpoint for a specific
        database engine.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_endpoint_settings(x_amz_target, request_options=request_options))

    def describe_endpoint_types(
        self, x_amz_target: XAmzTargetDescribeEndpointTypesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns information about the type of endpoints available.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_endpoint_types(x_amz_target, request_options=request_options))

    def describe_endpoints(
        self, x_amz_target: XAmzTargetDescribeEndpointsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns information about the endpoints for your account in the current region.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_endpoints(x_amz_target, request_options=request_options))

    def describe_event_categories(
        self,
        x_amz_target: XAmzTargetDescribeEventCategoriesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Lists categories for all event source types, or, if specified, for a specified source type. You can see a
        list of the event categories and source types in Working with Events and Notifications in the Database Migration
        Service User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_event_categories(x_amz_target, request_options=request_options))

    def describe_event_subscriptions(
        self,
        x_amz_target: XAmzTargetDescribeEventSubscriptionsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Lists all the event subscriptions for a customer account. The description of a subscription includes
        SubscriptionName, SNSTopicARN, CustomerID, SourceType, SourceID, CreationTime, and Status. If you specify
        SubscriptionName, this action lists the description for that subscription.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundFault ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_event_subscriptions(x_amz_target, request_options=request_options)
        )

    def describe_events(
        self, x_amz_target: XAmzTargetDescribeEventsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Lists events for a given source identifier and source type. You can also specify a start and end time. For
        more information on DMS events, see Working with Events and Notifications in the Database Migration Service User
        Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_events(x_amz_target, request_options=request_options))

    def describe_fleet_advisor_collectors(
        self,
        x_amz_target: XAmzTargetDescribeFleetAdvisorCollectorsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """End of support notice: On May 20, 2026, Amazon Web Services will end support for Amazon Web Services DMS
        Fleet Advisor;. After May 20, 2026, you will no longer be able to access the Amazon Web Services DMS Fleet
        Advisor; console or Amazon Web Services DMS Fleet Advisor; resources. For more information, see Amazon Web
        Services DMS Fleet Advisor end of support. Returns a list of the Fleet Advisor collectors in your account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidResourceStateFault ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_fleet_advisor_collectors(x_amz_target, request_options=request_options)
        )

    def describe_fleet_advisor_databases(
        self,
        x_amz_target: XAmzTargetDescribeFleetAdvisorDatabasesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """End of support notice: On May 20, 2026, Amazon Web Services will end support for Amazon Web Services DMS
        Fleet Advisor;. After May 20, 2026, you will no longer be able to access the Amazon Web Services DMS Fleet
        Advisor; console or Amazon Web Services DMS Fleet Advisor; resources. For more information, see Amazon Web
        Services DMS Fleet Advisor end of support. Returns a list of Fleet Advisor databases in your account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidResourceStateFault ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_fleet_advisor_databases(x_amz_target, request_options=request_options)
        )

    def describe_fleet_advisor_lsa_analysis(
        self,
        x_amz_target: XAmzTargetDescribeFleetAdvisorLsaAnalysisOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """End of support notice: On May 20, 2026, Amazon Web Services will end support for Amazon Web Services DMS
        Fleet Advisor;. After May 20, 2026, you will no longer be able to access the Amazon Web Services DMS Fleet
        Advisor; console or Amazon Web Services DMS Fleet Advisor; resources. For more information, see Amazon Web
        Services DMS Fleet Advisor end of support. Provides descriptions of large-scale assessment (LSA) analyses
        produced by your Fleet Advisor collectors.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidResourceStateFault ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_fleet_advisor_lsa_analysis(x_amz_target, request_options=request_options)
        )

    def describe_fleet_advisor_schema_object_summary(
        self,
        x_amz_target: XAmzTargetDescribeFleetAdvisorSchemaObjectSummaryOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """End of support notice: On May 20, 2026, Amazon Web Services will end support for Amazon Web Services DMS
        Fleet Advisor;. After May 20, 2026, you will no longer be able to access the Amazon Web Services DMS Fleet
        Advisor; console or Amazon Web Services DMS Fleet Advisor; resources. For more information, see Amazon Web
        Services DMS Fleet Advisor end of support. Provides descriptions of the schemas discovered by your Fleet Advisor
        collectors.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidResourceStateFault ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_fleet_advisor_schema_object_summary(
                x_amz_target, request_options=request_options
            ),
        )

    def describe_fleet_advisor_schemas(
        self,
        x_amz_target: XAmzTargetDescribeFleetAdvisorSchemasOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """End of support notice: On May 20, 2026, Amazon Web Services will end support for Amazon Web Services DMS
        Fleet Advisor;. After May 20, 2026, you will no longer be able to access the Amazon Web Services DMS Fleet
        Advisor; console or Amazon Web Services DMS Fleet Advisor; resources. For more information, see Amazon Web
        Services DMS Fleet Advisor end of support. Returns a list of schemas detected by Fleet Advisor Collectors in
        your account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidResourceStateFault ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_fleet_advisor_schemas(x_amz_target, request_options=request_options)
        )

    def describe_orderable_replication_instances(
        self,
        x_amz_target: XAmzTargetDescribeOrderableReplicationInstancesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns information about the replication instance types that can be created in the specified region.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_orderable_replication_instances(
                x_amz_target, request_options=request_options
            ),
        )

    def describe_pending_maintenance_actions(
        self,
        x_amz_target: XAmzTargetDescribePendingMaintenanceActionsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a list of upcoming maintenance events for replication instances in your account in the current
        Region.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundFault ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_pending_maintenance_actions(x_amz_target, request_options=request_options)
        )

    def describe_recommendation_limitations(
        self,
        x_amz_target: XAmzTargetDescribeRecommendationLimitationsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """End of support notice: On May 20, 2026, Amazon Web Services will end support for Amazon Web Services DMS
        Fleet Advisor;. After May 20, 2026, you will no longer be able to access the Amazon Web Services DMS Fleet
        Advisor; console or Amazon Web Services DMS Fleet Advisor; resources. For more information, see Amazon Web
        Services DMS Fleet Advisor end of support. Returns a paginated list of limitations for recommendations of target
        Amazon Web Services engines.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedFault; InvalidResourceStateFault ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_recommendation_limitations(x_amz_target, request_options=request_options)
        )

    def describe_recommendations(
        self,
        x_amz_target: XAmzTargetDescribeRecommendationsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """End of support notice: On May 20, 2026, Amazon Web Services will end support for Amazon Web Services DMS
        Fleet Advisor;. After May 20, 2026, you will no longer be able to access the Amazon Web Services DMS Fleet
        Advisor; console or Amazon Web Services DMS Fleet Advisor; resources. For more information, see Amazon Web
        Services DMS Fleet Advisor end of support. Returns a paginated list of target engine recommendations for your
        source databases.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedFault; InvalidResourceStateFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_recommendations(x_amz_target, request_options=request_options))

    def describe_refresh_schemas_status(
        self,
        x_amz_target: XAmzTargetDescribeRefreshSchemasStatusOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the status of the RefreshSchemas operation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidResourceStateFault; ResourceNotFoundFault ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_refresh_schemas_status(x_amz_target, request_options=request_options)
        )

    def describe_replication_instance_task_logs(
        self,
        x_amz_target: XAmzTargetDescribeReplicationInstanceTaskLogsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns information about the task logs for the specified task.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidResourceStateFault; ResourceNotFoundFault ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_replication_instance_task_logs(
                x_amz_target, request_options=request_options
            ),
        )

    def describe_replication_instances(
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
            self._with_raw_response.describe_replication_instances(x_amz_target, request_options=request_options)
        )

    def describe_replication_subnet_groups(
        self,
        x_amz_target: XAmzTargetDescribeReplicationSubnetGroupsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns information about the replication subnet groups.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundFault ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_replication_subnet_groups(x_amz_target, request_options=request_options)
        )

    def describe_replication_task_assessment_results(
        self,
        x_amz_target: XAmzTargetDescribeReplicationTaskAssessmentResultsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the task assessment results from the Amazon S3 bucket that DMS creates in your Amazon Web Services
        account. This action always returns the latest results. For more information about DMS task assessments, see
        Creating a task assessment report in the Database Migration Service User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundFault ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_replication_task_assessment_results(
                x_amz_target, request_options=request_options
            ),
        )

    def describe_replication_task_assessment_runs(
        self,
        x_amz_target: XAmzTargetDescribeReplicationTaskAssessmentRunsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a paginated list of premigration assessment runs based on filter settings. These filter settings can
        specify a combination of premigration assessment runs, migration tasks, replication instances, and assessment
        run status values. This operation doesn't return information about individual assessments. For this information,
        see the DescribeReplicationTaskIndividualAssessments operation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundFault ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_replication_task_assessment_runs(
                x_amz_target, request_options=request_options
            ),
        )

    def describe_replication_task_individual_assessments(
        self,
        x_amz_target: XAmzTargetDescribeReplicationTaskIndividualAssessmentsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a paginated list of individual assessments based on filter settings. These filter settings can
        specify a combination of premigration assessment runs, migration tasks, and assessment status values.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundFault ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_replication_task_individual_assessments(
                x_amz_target, request_options=request_options
            ),
        )

    def describe_replication_tasks(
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
        return unwrap(self._with_raw_response.describe_replication_tasks(x_amz_target, request_options=request_options))

    def describe_schemas(
        self, x_amz_target: XAmzTargetDescribeSchemasOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns information about the schema for the specified endpoint.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidResourceStateFault; ResourceNotFoundFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_schemas(x_amz_target, request_options=request_options))

    def describe_table_statistics(
        self,
        x_amz_target: XAmzTargetDescribeTableStatisticsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns table statistics on the database migration task, including table name, rows inserted, rows updated,
        and rows deleted. Note that the "last updated" column the DMS console only indicates the time that DMS last
        updated the table statistics record for a table. It does not indicate the time of the last update to the table.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedFault; InvalidResourceStateFault; ResourceNotFoundFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_table_statistics(x_amz_target, request_options=request_options))

    def import_certificate(
        self, x_amz_target: XAmzTargetImportCertificateOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Uploads the specified certificate.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidCertificateFault; KMSKeyNotAccessibleFault; ResourceAlreadyExistsFault;
                ResourceQuotaExceededFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.import_certificate(x_amz_target, request_options=request_options))

    def list_tags_for_resource(
        self, x_amz_target: XAmzTargetListTagsForResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Lists all metadata tags attached to an DMS resource, including replication instance, endpoint, subnet group,
        and migration task. For more information, see Tag data type description.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidResourceStateFault; ResourceNotFoundFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_tags_for_resource(x_amz_target, request_options=request_options))

    def modify_endpoint(
        self, x_amz_target: XAmzTargetModifyEndpointOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Modifies the specified endpoint. For a MySQL source or target endpoint, don't explicitly specify the database
        using the DatabaseName request parameter on the ModifyEndpoint API call. Specifying DatabaseName when you modify
        a MySQL endpoint replicates all the task tables to this single database. For MySQL endpoints, you specify the
        database only when you specify the schema in the table-mapping rules of the DMS task.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedFault; InvalidResourceStateFault; KMSKeyNotAccessibleFault;
                ResourceAlreadyExistsFault; ResourceNotFoundFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.modify_endpoint(x_amz_target, request_options=request_options))

    def modify_event_subscription(
        self,
        x_amz_target: XAmzTargetModifyEventSubscriptionOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies an existing DMS event notification subscription.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedFault; KMSAccessDeniedFault; KMSDisabledFault; KMSInvalidStateFault; KMSNotFoundFault;
                KMSThrottlingFault; ResourceNotFoundFault; ResourceQuotaExceededFault; SNSInvalidTopicFault;
                SNSNoAuthorizationFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.modify_event_subscription(x_amz_target, request_options=request_options))

    def modify_replication_instance(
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
            self._with_raw_response.modify_replication_instance(x_amz_target, request_options=request_options)
        )

    def modify_replication_subnet_group(
        self,
        x_amz_target: XAmzTargetModifyReplicationSubnetGroupOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies the settings for the specified replication subnet group.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedFault; InvalidSubnet; ReplicationSubnetGroupDoesNotCoverEnoughAZs;
                ResourceNotFoundFault; ResourceQuotaExceededFault; SubnetAlreadyInUse ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.modify_replication_subnet_group(x_amz_target, request_options=request_options)
        )

    def modify_replication_task(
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
        return unwrap(self._with_raw_response.modify_replication_task(x_amz_target, request_options=request_options))

    def move_replication_task(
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
        return unwrap(self._with_raw_response.move_replication_task(x_amz_target, request_options=request_options))

    def reboot_replication_instance(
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
            self._with_raw_response.reboot_replication_instance(x_amz_target, request_options=request_options)
        )

    def refresh_schemas(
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
        return unwrap(self._with_raw_response.refresh_schemas(x_amz_target, request_options=request_options))

    def reload_tables(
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
        return unwrap(self._with_raw_response.reload_tables(x_amz_target, request_options=request_options))

    def remove_tags_from_resource(
        self,
        x_amz_target: XAmzTargetRemoveTagsFromResourceOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Removes metadata tags from an DMS resource, including replication instance, endpoint, subnet group, and
        migration task. For more information, see Tag data type description.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidResourceStateFault; ResourceNotFoundFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.remove_tags_from_resource(x_amz_target, request_options=request_options))

    def run_fleet_advisor_lsa_analysis(
        self,
        x_amz_target: XAmzTargetRunFleetAdvisorLsaAnalysisOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """End of support notice: On May 20, 2026, Amazon Web Services will end support for Amazon Web Services DMS
        Fleet Advisor;. After May 20, 2026, you will no longer be able to access the Amazon Web Services DMS Fleet
        Advisor; console or Amazon Web Services DMS Fleet Advisor; resources. For more information, see Amazon Web
        Services DMS Fleet Advisor end of support. Runs large-scale assessment (LSA) analysis on every Fleet Advisor
        collector in your account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidResourceStateFault; ResourceNotFoundFault ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.run_fleet_advisor_lsa_analysis(x_amz_target, request_options=request_options)
        )

    def start_recommendations(
        self, x_amz_target: XAmzTargetStartRecommendationsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """End of support notice: On May 20, 2026, Amazon Web Services will end support for Amazon Web Services DMS
        Fleet Advisor;. After May 20, 2026, you will no longer be able to access the Amazon Web Services DMS Fleet
        Advisor; console or Amazon Web Services DMS Fleet Advisor; resources. For more information, see Amazon Web
        Services DMS Fleet Advisor end of support. Starts the analysis of your source database to provide
        recommendations of target engines. You can create recommendations for multiple source databases using
        BatchStartRecommendations.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedFault; InvalidResourceStateFault; ResourceNotFoundFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.start_recommendations(x_amz_target, request_options=request_options))

    def start_replication_task(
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
        return unwrap(self._with_raw_response.start_replication_task(x_amz_target, request_options=request_options))

    def start_replication_task_assessment(
        self,
        x_amz_target: XAmzTargetStartReplicationTaskAssessmentOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Starts the replication task assessment for unsupported data types in the source database. You can only use
        this operation for a task if the following conditions are true: The task must be in the stopped state. The task
        must have successful connections to the source and target. If either of these conditions are not met, an
        InvalidResourceStateFault error will result. For information about DMS task assessments, see Creating a task
        assessment report in the Database Migration Service User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidResourceStateFault; ResourceNotFoundFault ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.start_replication_task_assessment(x_amz_target, request_options=request_options)
        )

    def start_replication_task_assessment_run(
        self,
        x_amz_target: XAmzTargetStartReplicationTaskAssessmentRunOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Starts a new premigration assessment run for one or more individual assessments of a migration task. The
        assessments that you can specify depend on the source and target database engine and the migration type defined
        for the given task. To run this operation, your migration task must already be created. After you run this
        operation, you can review the status of each individual assessment. You can also run the migration task manually
        after the assessment run and its individual assessments complete.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedFault; InvalidResourceStateFault; KMSAccessDeniedFault; KMSDisabledFault; KMSFault;
                KMSInvalidStateFault; KMSKeyNotAccessibleFault; KMSNotFoundFault; ResourceAlreadyExistsFault;
                ResourceNotFoundFault; S3AccessDeniedFault; S3ResourceNotFoundFault ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.start_replication_task_assessment_run(x_amz_target, request_options=request_options)
        )

    def stop_replication_task(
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
        return unwrap(self._with_raw_response.stop_replication_task(x_amz_target, request_options=request_options))

    def test_connection(
        self, x_amz_target: XAmzTargetTestConnectionOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Tests the connection between the replication instance and the endpoint.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedFault; InvalidResourceStateFault; KMSKeyNotAccessibleFault; ResourceNotFoundFault;
                ResourceQuotaExceededFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.test_connection(x_amz_target, request_options=request_options))

    def update_subscriptions_to_event_bridge(
        self,
        x_amz_target: XAmzTargetUpdateSubscriptionsToEventBridgeOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Migrates 10 active and enabled Amazon SNS subscriptions at a time and converts them to corresponding Amazon
        EventBridge rules. By default, this operation migrates subscriptions only when all your replication instance
        versions are 3.4.5 or higher. If any replication instances are from versions earlier than 3.4.5, the operation
        raises an error and tells you to upgrade these instances to version 3.4.5 or higher. To enable migration
        regardless of version, set the Force option to true. However, if you don't upgrade instances earlier than
        version 3.4.5, some types of events might not be available when you use Amazon EventBridge. To call this
        operation, make sure that you have certain permissions added to your user account. For more information, see
        Migrating event subscriptions to Amazon EventBridge in the Amazon Web Services Database Migration Service User
        Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedFault; InvalidResourceStateFault ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.update_subscriptions_to_event_bridge(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AwsDatabaseMigrationServiceWithRawResponse:
        return self._with_raw_response


class AsyncAwsDatabaseMigrationService:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncAwsDatabaseMigrationServiceWithRawResponse(client, server, auth)

    async def add_tags_to_resource(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Adds metadata tags to an DMS resource, including replication instance, endpoint, subnet group, and migration
        task. These tags can also be used with cost allocation reporting to track cost associated with DMS resources, or
        used in a Condition statement in an IAM policy for DMS. For more information, see Tag data type description.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidResourceStateFault; ResourceNotFoundFault ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.add_tags_to_resource(x_amz_target, request_options=request_options))

    async def apply_pending_maintenance_action(
        self,
        x_amz_target: XAmzTargetApplyPendingMaintenanceActionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Applies a pending maintenance action to a resource (for example, to a replication instance).

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundFault ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.apply_pending_maintenance_action(
                x_amz_target, request_options=request_options
            ),
        )

    async def batch_start_recommendations(
        self,
        x_amz_target: XAmzTargetBatchStartRecommendationsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """End of support notice: On May 20, 2026, Amazon Web Services will end support for Amazon Web Services DMS
        Fleet Advisor;. After May 20, 2026, you will no longer be able to access the Amazon Web Services DMS Fleet
        Advisor; console or Amazon Web Services DMS Fleet Advisor; resources. For more information, see Amazon Web
        Services DMS Fleet Advisor end of support. Starts the analysis of up to 20 source databases to recommend target
        engines for each source database. This is a batch version of StartRecommendations. The result of analysis of
        each source database is reported individually in the response. Because the batch request can result in a
        combination of successful and unsuccessful actions, you should check for batch errors even when the call returns
        an HTTP status code of 200.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedFault; InvalidResourceStateFault; ResourceNotFoundFault ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.batch_start_recommendations(x_amz_target, request_options=request_options)
        )

    async def cancel_replication_task_assessment_run(
        self,
        x_amz_target: XAmzTargetCancelReplicationTaskAssessmentRunOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Cancels a single premigration assessment run. This operation prevents any individual assessments from running
        if they haven't started running. It also attempts to cancel any individual assessments that are currently
        running.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedFault; InvalidResourceStateFault; ResourceNotFoundFault ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.cancel_replication_task_assessment_run(
                x_amz_target, request_options=request_options
            ),
        )

    async def create_endpoint(
        self, x_amz_target: XAmzTargetCreateEndpointOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Creates an endpoint using the provided settings. For a MySQL source or target endpoint, don't explicitly
        specify the database using the DatabaseName request parameter on the CreateEndpoint API call. Specifying
        DatabaseName when you create a MySQL endpoint replicates all the task tables to this single database. For MySQL
        endpoints, you specify the database only when you specify the schema in the table-mapping rules of the DMS task.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedFault; InvalidResourceStateFault; KMSKeyNotAccessibleFault;
                ResourceAlreadyExistsFault; ResourceNotFoundFault; ResourceQuotaExceededFault; S3AccessDeniedFault
                ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_endpoint(x_amz_target, request_options=request_options))

    async def create_event_subscription(
        self,
        x_amz_target: XAmzTargetCreateEventSubscriptionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates an DMS event notification subscription. You can specify the type of source (SourceType) you want to
        be notified of, provide a list of DMS source IDs (SourceIds) that triggers the events, and provide a list of
        event categories (EventCategories) for events you want to be notified of. If you specify both the SourceType and
        SourceIds, such as SourceType = replication-instance and SourceIdentifier = my-replinstance, you will be
        notified of all the replication instance events for the specified source. If you specify a SourceType but don't
        specify a SourceIdentifier, you receive notice of the events for that source type for all your DMS sources. If
        you don't specify either SourceType nor SourceIdentifier, you will be notified of events generated from all DMS
        sources belonging to your customer account. For more information about DMS events, see Working with Events and
        Notifications in the Database Migration Service User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: KMSAccessDeniedFault; KMSDisabledFault; KMSInvalidStateFault; KMSNotFoundFault;
                KMSThrottlingFault; ResourceAlreadyExistsFault; ResourceNotFoundFault; ResourceQuotaExceededFault;
                SNSInvalidTopicFault; SNSNoAuthorizationFault ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.create_event_subscription(x_amz_target, request_options=request_options)
        )

    async def create_fleet_advisor_collector(
        self,
        x_amz_target: XAmzTargetCreateFleetAdvisorCollectorOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """End of support notice: On May 20, 2026, Amazon Web Services will end support for Amazon Web Services DMS
        Fleet Advisor;. After May 20, 2026, you will no longer be able to access the Amazon Web Services DMS Fleet
        Advisor; console or Amazon Web Services DMS Fleet Advisor; resources. For more information, see Amazon Web
        Services DMS Fleet Advisor end of support. Creates a Fleet Advisor collector using the specified parameters.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedFault; InvalidResourceStateFault; ResourceQuotaExceededFault; S3AccessDeniedFault;
                S3ResourceNotFoundFault ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.create_fleet_advisor_collector(x_amz_target, request_options=request_options)
        )

    async def create_replication_instance(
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
            await self._with_raw_response.create_replication_instance(x_amz_target, request_options=request_options)
        )

    async def create_replication_subnet_group(
        self,
        x_amz_target: XAmzTargetCreateReplicationSubnetGroupOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a replication subnet group given a list of the subnet IDs in a VPC. The VPC needs to have at least
        one subnet in at least two availability zones in the Amazon Web Services Region, otherwise the service will
        throw a ReplicationSubnetGroupDoesNotCoverEnoughAZs exception. If a replication subnet group exists in your
        Amazon Web Services account, the CreateReplicationSubnetGroup action returns the following error message: The
        Replication Subnet Group already exists. In this case, delete the existing replication subnet group. To do so,
        use the DeleteReplicationSubnetGroup action. Optionally, choose Subnet groups in the DMS console, then choose
        your subnet group. Next, choose Delete from Actions.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedFault; InvalidSubnet; ReplicationSubnetGroupDoesNotCoverEnoughAZs;
                ResourceAlreadyExistsFault; ResourceNotFoundFault; ResourceQuotaExceededFault ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.create_replication_subnet_group(x_amz_target, request_options=request_options)
        )

    async def create_replication_task(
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
            await self._with_raw_response.create_replication_task(x_amz_target, request_options=request_options)
        )

    async def delete_certificate(
        self,
        x_amz_target: XAmzTargetDeleteCertificateOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified certificate.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidResourceStateFault; ResourceNotFoundFault ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_certificate(x_amz_target, request_options=request_options))

    async def delete_connection(
        self, x_amz_target: XAmzTargetDeleteConnectionOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Deletes the connection between a replication instance and an endpoint.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedFault; InvalidResourceStateFault; ResourceNotFoundFault ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_connection(x_amz_target, request_options=request_options))

    async def delete_endpoint(
        self, x_amz_target: XAmzTargetDeleteEndpointOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Deletes the specified endpoint. All tasks associated with the endpoint must be deleted before you can delete
        the endpoint.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidResourceStateFault; ResourceNotFoundFault ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_endpoint(x_amz_target, request_options=request_options))

    async def delete_event_subscription(
        self,
        x_amz_target: XAmzTargetDeleteEventSubscriptionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes an DMS event subscription.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedFault; InvalidResourceStateFault; ResourceNotFoundFault ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_event_subscription(x_amz_target, request_options=request_options)
        )

    async def delete_fleet_advisor_collector(
        self,
        x_amz_target: XAmzTargetDeleteFleetAdvisorCollectorOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """End of support notice: On May 20, 2026, Amazon Web Services will end support for Amazon Web Services DMS
        Fleet Advisor;. After May 20, 2026, you will no longer be able to access the Amazon Web Services DMS Fleet
        Advisor; console or Amazon Web Services DMS Fleet Advisor; resources. For more information, see Amazon Web
        Services DMS Fleet Advisor end of support. Deletes the specified Fleet Advisor collector.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedFault; InvalidResourceStateFault CollectorNotFoundFault ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_fleet_advisor_collector(x_amz_target, request_options=request_options)
        )

    async def delete_fleet_advisor_databases(
        self,
        x_amz_target: XAmzTargetDeleteFleetAdvisorDatabasesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """End of support notice: On May 20, 2026, Amazon Web Services will end support for Amazon Web Services DMS
        Fleet Advisor;. After May 20, 2026, you will no longer be able to access the Amazon Web Services DMS Fleet
        Advisor; console or Amazon Web Services DMS Fleet Advisor; resources. For more information, see Amazon Web
        Services DMS Fleet Advisor end of support. Deletes the specified Fleet Advisor collector databases.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedFault; InvalidOperationFault; ResourceNotFoundFault ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_fleet_advisor_databases(x_amz_target, request_options=request_options)
        )

    async def delete_replication_instance(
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
            await self._with_raw_response.delete_replication_instance(x_amz_target, request_options=request_options)
        )

    async def delete_replication_subnet_group(
        self,
        x_amz_target: XAmzTargetDeleteReplicationSubnetGroupOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a subnet group.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedFault; InvalidResourceStateFault; ResourceNotFoundFault ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_replication_subnet_group(x_amz_target, request_options=request_options)
        )

    async def delete_replication_task(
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
            await self._with_raw_response.delete_replication_task(x_amz_target, request_options=request_options)
        )

    async def delete_replication_task_assessment_run(
        self,
        x_amz_target: XAmzTargetDeleteReplicationTaskAssessmentRunOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the record of a single premigration assessment run. This operation removes all metadata that DMS
        maintains about this assessment run. However, the operation leaves untouched all information about this
        assessment run that is stored in your Amazon S3 bucket.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedFault; InvalidResourceStateFault; ResourceNotFoundFault ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_replication_task_assessment_run(
                x_amz_target, request_options=request_options
            ),
        )

    async def describe_account_attributes(
        self,
        x_amz_target: XAmzTargetDescribeAccountAttributesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists all of the DMS attributes for a customer account. These attributes include DMS quotas for the account
        and a unique account identifier in a particular DMS region. DMS quotas include a list of resource quotas
        supported by the account, such as the number of replication instances allowed. The description for each resource
        quota, includes the quota name, current usage toward that quota, and the quota's maximum value. DMS uses the
        unique account identifier to name each artifact used by DMS in the given region. This command does not take any
        parameters.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_account_attributes(x_amz_target, request_options=request_options)
        )

    async def describe_applicable_individual_assessments(
        self,
        x_amz_target: XAmzTargetDescribeApplicableIndividualAssessmentsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Provides a list of individual assessments that you can specify for a new premigration assessment run, given
        one or more parameters. If you specify an existing migration task, this operation provides the default
        individual assessments you can specify for that task. Otherwise, the specified parameters model elements of a
        possible migration task on which to base a premigration assessment run. To use these migration task modeling
        parameters, you must specify an existing replication instance, a source database engine, a target database
        engine, and a migration type. This combination of parameters potentially limits the default individual
        assessments available for an assessment run created for a corresponding migration task. If you specify no
        parameters, this operation provides a list of all possible individual assessments that you can specify for an
        assessment run. If you specify any one of the task modeling parameters, you must specify all of them or the
        operation cannot provide a list of individual assessments. The only parameter that you can specify alone is for
        an existing migration task. The specified task definition then determines the default list of individual
        assessments that yo

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedFault; InvalidResourceStateFault; ResourceNotFoundFault ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_applicable_individual_assessments(
                x_amz_target, request_options=request_options
            ),
        )

    async def describe_certificates(
        self,
        x_amz_target: XAmzTargetDescribeCertificatesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Provides a description of the certificate.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundFault ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_certificates(x_amz_target, request_options=request_options)
        )

    async def describe_connections(
        self,
        x_amz_target: XAmzTargetDescribeConnectionsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the status of the connections that have been made between the replication instance and an endpoint.
        Connections are created when you test an endpoint.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundFault ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_connections(x_amz_target, request_options=request_options))

    async def describe_endpoint_settings(
        self,
        x_amz_target: XAmzTargetDescribeEndpointSettingsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns information about the possible endpoint settings available when you create an endpoint for a specific
        database engine.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_endpoint_settings(x_amz_target, request_options=request_options)
        )

    async def describe_endpoint_types(
        self,
        x_amz_target: XAmzTargetDescribeEndpointTypesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns information about the type of endpoints available.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_endpoint_types(x_amz_target, request_options=request_options)
        )

    async def describe_endpoints(
        self,
        x_amz_target: XAmzTargetDescribeEndpointsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns information about the endpoints for your account in the current region.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundFault ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_endpoints(x_amz_target, request_options=request_options))

    async def describe_event_categories(
        self,
        x_amz_target: XAmzTargetDescribeEventCategoriesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists categories for all event source types, or, if specified, for a specified source type. You can see a
        list of the event categories and source types in Working with Events and Notifications in the Database Migration
        Service User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_event_categories(x_amz_target, request_options=request_options)
        )

    async def describe_event_subscriptions(
        self,
        x_amz_target: XAmzTargetDescribeEventSubscriptionsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists all the event subscriptions for a customer account. The description of a subscription includes
        SubscriptionName, SNSTopicARN, CustomerID, SourceType, SourceID, CreationTime, and Status. If you specify
        SubscriptionName, this action lists the description for that subscription.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundFault ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_event_subscriptions(x_amz_target, request_options=request_options)
        )

    async def describe_events(
        self, x_amz_target: XAmzTargetDescribeEventsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Lists events for a given source identifier and source type. You can also specify a start and end time. For
        more information on DMS events, see Working with Events and Notifications in the Database Migration Service User
        Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_events(x_amz_target, request_options=request_options))

    async def describe_fleet_advisor_collectors(
        self,
        x_amz_target: XAmzTargetDescribeFleetAdvisorCollectorsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """End of support notice: On May 20, 2026, Amazon Web Services will end support for Amazon Web Services DMS
        Fleet Advisor;. After May 20, 2026, you will no longer be able to access the Amazon Web Services DMS Fleet
        Advisor; console or Amazon Web Services DMS Fleet Advisor; resources. For more information, see Amazon Web
        Services DMS Fleet Advisor end of support. Returns a list of the Fleet Advisor collectors in your account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidResourceStateFault ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_fleet_advisor_collectors(
                x_amz_target, request_options=request_options
            ),
        )

    async def describe_fleet_advisor_databases(
        self,
        x_amz_target: XAmzTargetDescribeFleetAdvisorDatabasesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """End of support notice: On May 20, 2026, Amazon Web Services will end support for Amazon Web Services DMS
        Fleet Advisor;. After May 20, 2026, you will no longer be able to access the Amazon Web Services DMS Fleet
        Advisor; console or Amazon Web Services DMS Fleet Advisor; resources. For more information, see Amazon Web
        Services DMS Fleet Advisor end of support. Returns a list of Fleet Advisor databases in your account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidResourceStateFault ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_fleet_advisor_databases(
                x_amz_target, request_options=request_options
            ),
        )

    async def describe_fleet_advisor_lsa_analysis(
        self,
        x_amz_target: XAmzTargetDescribeFleetAdvisorLsaAnalysisOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """End of support notice: On May 20, 2026, Amazon Web Services will end support for Amazon Web Services DMS
        Fleet Advisor;. After May 20, 2026, you will no longer be able to access the Amazon Web Services DMS Fleet
        Advisor; console or Amazon Web Services DMS Fleet Advisor; resources. For more information, see Amazon Web
        Services DMS Fleet Advisor end of support. Provides descriptions of large-scale assessment (LSA) analyses
        produced by your Fleet Advisor collectors.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidResourceStateFault ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_fleet_advisor_lsa_analysis(
                x_amz_target, request_options=request_options
            ),
        )

    async def describe_fleet_advisor_schema_object_summary(
        self,
        x_amz_target: XAmzTargetDescribeFleetAdvisorSchemaObjectSummaryOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """End of support notice: On May 20, 2026, Amazon Web Services will end support for Amazon Web Services DMS
        Fleet Advisor;. After May 20, 2026, you will no longer be able to access the Amazon Web Services DMS Fleet
        Advisor; console or Amazon Web Services DMS Fleet Advisor; resources. For more information, see Amazon Web
        Services DMS Fleet Advisor end of support. Provides descriptions of the schemas discovered by your Fleet Advisor
        collectors.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidResourceStateFault ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_fleet_advisor_schema_object_summary(
                x_amz_target, request_options=request_options
            ),
        )

    async def describe_fleet_advisor_schemas(
        self,
        x_amz_target: XAmzTargetDescribeFleetAdvisorSchemasOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """End of support notice: On May 20, 2026, Amazon Web Services will end support for Amazon Web Services DMS
        Fleet Advisor;. After May 20, 2026, you will no longer be able to access the Amazon Web Services DMS Fleet
        Advisor; console or Amazon Web Services DMS Fleet Advisor; resources. For more information, see Amazon Web
        Services DMS Fleet Advisor end of support. Returns a list of schemas detected by Fleet Advisor Collectors in
        your account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidResourceStateFault ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_fleet_advisor_schemas(x_amz_target, request_options=request_options)
        )

    async def describe_orderable_replication_instances(
        self,
        x_amz_target: XAmzTargetDescribeOrderableReplicationInstancesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns information about the replication instance types that can be created in the specified region.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_orderable_replication_instances(
                x_amz_target, request_options=request_options
            ),
        )

    async def describe_pending_maintenance_actions(
        self,
        x_amz_target: XAmzTargetDescribePendingMaintenanceActionsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a list of upcoming maintenance events for replication instances in your account in the current
        Region.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundFault ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_pending_maintenance_actions(
                x_amz_target, request_options=request_options
            ),
        )

    async def describe_recommendation_limitations(
        self,
        x_amz_target: XAmzTargetDescribeRecommendationLimitationsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """End of support notice: On May 20, 2026, Amazon Web Services will end support for Amazon Web Services DMS
        Fleet Advisor;. After May 20, 2026, you will no longer be able to access the Amazon Web Services DMS Fleet
        Advisor; console or Amazon Web Services DMS Fleet Advisor; resources. For more information, see Amazon Web
        Services DMS Fleet Advisor end of support. Returns a paginated list of limitations for recommendations of target
        Amazon Web Services engines.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedFault; InvalidResourceStateFault ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_recommendation_limitations(
                x_amz_target, request_options=request_options
            ),
        )

    async def describe_recommendations(
        self,
        x_amz_target: XAmzTargetDescribeRecommendationsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """End of support notice: On May 20, 2026, Amazon Web Services will end support for Amazon Web Services DMS
        Fleet Advisor;. After May 20, 2026, you will no longer be able to access the Amazon Web Services DMS Fleet
        Advisor; console or Amazon Web Services DMS Fleet Advisor; resources. For more information, see Amazon Web
        Services DMS Fleet Advisor end of support. Returns a paginated list of target engine recommendations for your
        source databases.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedFault; InvalidResourceStateFault ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_recommendations(x_amz_target, request_options=request_options)
        )

    async def describe_refresh_schemas_status(
        self,
        x_amz_target: XAmzTargetDescribeRefreshSchemasStatusOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the status of the RefreshSchemas operation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidResourceStateFault; ResourceNotFoundFault ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_refresh_schemas_status(x_amz_target, request_options=request_options)
        )

    async def describe_replication_instance_task_logs(
        self,
        x_amz_target: XAmzTargetDescribeReplicationInstanceTaskLogsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns information about the task logs for the specified task.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidResourceStateFault; ResourceNotFoundFault ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_replication_instance_task_logs(
                x_amz_target, request_options=request_options
            ),
        )

    async def describe_replication_instances(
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
            await self._with_raw_response.describe_replication_instances(x_amz_target, request_options=request_options)
        )

    async def describe_replication_subnet_groups(
        self,
        x_amz_target: XAmzTargetDescribeReplicationSubnetGroupsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns information about the replication subnet groups.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundFault ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_replication_subnet_groups(
                x_amz_target, request_options=request_options
            ),
        )

    async def describe_replication_task_assessment_results(
        self,
        x_amz_target: XAmzTargetDescribeReplicationTaskAssessmentResultsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the task assessment results from the Amazon S3 bucket that DMS creates in your Amazon Web Services
        account. This action always returns the latest results. For more information about DMS task assessments, see
        Creating a task assessment report in the Database Migration Service User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundFault ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_replication_task_assessment_results(
                x_amz_target, request_options=request_options
            ),
        )

    async def describe_replication_task_assessment_runs(
        self,
        x_amz_target: XAmzTargetDescribeReplicationTaskAssessmentRunsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a paginated list of premigration assessment runs based on filter settings. These filter settings can
        specify a combination of premigration assessment runs, migration tasks, replication instances, and assessment
        run status values. This operation doesn't return information about individual assessments. For this information,
        see the DescribeReplicationTaskIndividualAssessments operation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundFault ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_replication_task_assessment_runs(
                x_amz_target, request_options=request_options
            ),
        )

    async def describe_replication_task_individual_assessments(
        self,
        x_amz_target: XAmzTargetDescribeReplicationTaskIndividualAssessmentsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a paginated list of individual assessments based on filter settings. These filter settings can
        specify a combination of premigration assessment runs, migration tasks, and assessment status values.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundFault ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_replication_task_individual_assessments(
                x_amz_target, request_options=request_options
            ),
        )

    async def describe_replication_tasks(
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
            await self._with_raw_response.describe_replication_tasks(x_amz_target, request_options=request_options)
        )

    async def describe_schemas(
        self, x_amz_target: XAmzTargetDescribeSchemasOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Returns information about the schema for the specified endpoint.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidResourceStateFault; ResourceNotFoundFault ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_schemas(x_amz_target, request_options=request_options))

    async def describe_table_statistics(
        self,
        x_amz_target: XAmzTargetDescribeTableStatisticsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns table statistics on the database migration task, including table name, rows inserted, rows updated,
        and rows deleted. Note that the "last updated" column the DMS console only indicates the time that DMS last
        updated the table statistics record for a table. It does not indicate the time of the last update to the table.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedFault; InvalidResourceStateFault; ResourceNotFoundFault ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_table_statistics(x_amz_target, request_options=request_options)
        )

    async def import_certificate(
        self,
        x_amz_target: XAmzTargetImportCertificateOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Uploads the specified certificate.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidCertificateFault; KMSKeyNotAccessibleFault; ResourceAlreadyExistsFault;
                ResourceQuotaExceededFault ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.import_certificate(x_amz_target, request_options=request_options))

    async def list_tags_for_resource(
        self,
        x_amz_target: XAmzTargetListTagsForResourceOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists all metadata tags attached to an DMS resource, including replication instance, endpoint, subnet group,
        and migration task. For more information, see Tag data type description.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidResourceStateFault; ResourceNotFoundFault ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_tags_for_resource(x_amz_target, request_options=request_options)
        )

    async def modify_endpoint(
        self, x_amz_target: XAmzTargetModifyEndpointOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Modifies the specified endpoint. For a MySQL source or target endpoint, don't explicitly specify the database
        using the DatabaseName request parameter on the ModifyEndpoint API call. Specifying DatabaseName when you modify
        a MySQL endpoint replicates all the task tables to this single database. For MySQL endpoints, you specify the
        database only when you specify the schema in the table-mapping rules of the DMS task.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedFault; InvalidResourceStateFault; KMSKeyNotAccessibleFault;
                ResourceAlreadyExistsFault; ResourceNotFoundFault ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.modify_endpoint(x_amz_target, request_options=request_options))

    async def modify_event_subscription(
        self,
        x_amz_target: XAmzTargetModifyEventSubscriptionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies an existing DMS event notification subscription.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedFault; KMSAccessDeniedFault; KMSDisabledFault; KMSInvalidStateFault; KMSNotFoundFault;
                KMSThrottlingFault; ResourceNotFoundFault; ResourceQuotaExceededFault; SNSInvalidTopicFault;
                SNSNoAuthorizationFault ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.modify_event_subscription(x_amz_target, request_options=request_options)
        )

    async def modify_replication_instance(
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
            await self._with_raw_response.modify_replication_instance(x_amz_target, request_options=request_options)
        )

    async def modify_replication_subnet_group(
        self,
        x_amz_target: XAmzTargetModifyReplicationSubnetGroupOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies the settings for the specified replication subnet group.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedFault; InvalidSubnet; ReplicationSubnetGroupDoesNotCoverEnoughAZs;
                ResourceNotFoundFault; ResourceQuotaExceededFault; SubnetAlreadyInUse ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.modify_replication_subnet_group(x_amz_target, request_options=request_options)
        )

    async def modify_replication_task(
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
            await self._with_raw_response.modify_replication_task(x_amz_target, request_options=request_options)
        )

    async def move_replication_task(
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
            await self._with_raw_response.move_replication_task(x_amz_target, request_options=request_options)
        )

    async def reboot_replication_instance(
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
            await self._with_raw_response.reboot_replication_instance(x_amz_target, request_options=request_options)
        )

    async def refresh_schemas(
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
        return unwrap(await self._with_raw_response.refresh_schemas(x_amz_target, request_options=request_options))

    async def reload_tables(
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
        return unwrap(await self._with_raw_response.reload_tables(x_amz_target, request_options=request_options))

    async def remove_tags_from_resource(
        self,
        x_amz_target: XAmzTargetRemoveTagsFromResourceOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Removes metadata tags from an DMS resource, including replication instance, endpoint, subnet group, and
        migration task. For more information, see Tag data type description.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidResourceStateFault; ResourceNotFoundFault ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.remove_tags_from_resource(x_amz_target, request_options=request_options)
        )

    async def run_fleet_advisor_lsa_analysis(
        self,
        x_amz_target: XAmzTargetRunFleetAdvisorLsaAnalysisOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """End of support notice: On May 20, 2026, Amazon Web Services will end support for Amazon Web Services DMS
        Fleet Advisor;. After May 20, 2026, you will no longer be able to access the Amazon Web Services DMS Fleet
        Advisor; console or Amazon Web Services DMS Fleet Advisor; resources. For more information, see Amazon Web
        Services DMS Fleet Advisor end of support. Runs large-scale assessment (LSA) analysis on every Fleet Advisor
        collector in your account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidResourceStateFault; ResourceNotFoundFault ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.run_fleet_advisor_lsa_analysis(x_amz_target, request_options=request_options)
        )

    async def start_recommendations(
        self,
        x_amz_target: XAmzTargetStartRecommendationsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """End of support notice: On May 20, 2026, Amazon Web Services will end support for Amazon Web Services DMS
        Fleet Advisor;. After May 20, 2026, you will no longer be able to access the Amazon Web Services DMS Fleet
        Advisor; console or Amazon Web Services DMS Fleet Advisor; resources. For more information, see Amazon Web
        Services DMS Fleet Advisor end of support. Starts the analysis of your source database to provide
        recommendations of target engines. You can create recommendations for multiple source databases using
        BatchStartRecommendations.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedFault; InvalidResourceStateFault; ResourceNotFoundFault ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.start_recommendations(x_amz_target, request_options=request_options)
        )

    async def start_replication_task(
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
            await self._with_raw_response.start_replication_task(x_amz_target, request_options=request_options)
        )

    async def start_replication_task_assessment(
        self,
        x_amz_target: XAmzTargetStartReplicationTaskAssessmentOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Starts the replication task assessment for unsupported data types in the source database. You can only use
        this operation for a task if the following conditions are true: The task must be in the stopped state. The task
        must have successful connections to the source and target. If either of these conditions are not met, an
        InvalidResourceStateFault error will result. For information about DMS task assessments, see Creating a task
        assessment report in the Database Migration Service User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidResourceStateFault; ResourceNotFoundFault ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.start_replication_task_assessment(
                x_amz_target, request_options=request_options
            ),
        )

    async def start_replication_task_assessment_run(
        self,
        x_amz_target: XAmzTargetStartReplicationTaskAssessmentRunOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Starts a new premigration assessment run for one or more individual assessments of a migration task. The
        assessments that you can specify depend on the source and target database engine and the migration type defined
        for the given task. To run this operation, your migration task must already be created. After you run this
        operation, you can review the status of each individual assessment. You can also run the migration task manually
        after the assessment run and its individual assessments complete.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedFault; InvalidResourceStateFault; KMSAccessDeniedFault; KMSDisabledFault; KMSFault;
                KMSInvalidStateFault; KMSKeyNotAccessibleFault; KMSNotFoundFault; ResourceAlreadyExistsFault;
                ResourceNotFoundFault; S3AccessDeniedFault; S3ResourceNotFoundFault ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.start_replication_task_assessment_run(
                x_amz_target, request_options=request_options
            ),
        )

    async def stop_replication_task(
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
            await self._with_raw_response.stop_replication_task(x_amz_target, request_options=request_options)
        )

    async def test_connection(
        self, x_amz_target: XAmzTargetTestConnectionOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Tests the connection between the replication instance and the endpoint.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedFault; InvalidResourceStateFault; KMSKeyNotAccessibleFault; ResourceNotFoundFault;
                ResourceQuotaExceededFault ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.test_connection(x_amz_target, request_options=request_options))

    async def update_subscriptions_to_event_bridge(
        self,
        x_amz_target: XAmzTargetUpdateSubscriptionsToEventBridgeOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Migrates 10 active and enabled Amazon SNS subscriptions at a time and converts them to corresponding Amazon
        EventBridge rules. By default, this operation migrates subscriptions only when all your replication instance
        versions are 3.4.5 or higher. If any replication instances are from versions earlier than 3.4.5, the operation
        raises an error and tells you to upgrade these instances to version 3.4.5 or higher. To enable migration
        regardless of version, set the Force option to true. However, if you don't upgrade instances earlier than
        version 3.4.5, some types of events might not be available when you use Amazon EventBridge. To call this
        operation, make sure that you have certain permissions added to your user account. For more information, see
        Migrating event subscriptions to Amazon EventBridge in the Amazon Web Services Database Migration Service User
        Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedFault; InvalidResourceStateFault ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.update_subscriptions_to_event_bridge(
                x_amz_target, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncAwsDatabaseMigrationServiceWithRawResponse:
        return self._with_raw_response


class AwsDatabaseMigrationServiceWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def add_tags_to_resource(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, AddTagsToResourceErrorBody]:
        """Adds metadata tags to an DMS resource, including replication instance, endpoint, subnet group, and migration
        task. These tags can also be used with cost allocation reporting to track cost associated with DMS resources, or
        used in a Condition statement in an IAM policy for DMS. For more information, see Tag data type description.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#AddTagsToResource"),
            headers=[param[XAmzTargetOrStr]("X-Amz-Target", x_amz_target), param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=add_tags_to_resource_error_mapper,
            request_options=request_options,
        )

    def apply_pending_maintenance_action(
        self,
        x_amz_target: XAmzTargetApplyPendingMaintenanceActionOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ApplyPendingMaintenanceActionErrorBody]:
        """Applies a pending maintenance action to a resource (for example, to a replication instance).

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ApplyPendingMaintenanceAction"),
            headers=[
                param[XAmzTargetApplyPendingMaintenanceActionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=apply_pending_maintenance_action_error_mapper,
            request_options=request_options,
        )

    def batch_start_recommendations(
        self,
        x_amz_target: XAmzTargetBatchStartRecommendationsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, BatchStartRecommendationsErrorBody]:
        """End of support notice: On May 20, 2026, Amazon Web Services will end support for Amazon Web Services DMS
        Fleet Advisor;. After May 20, 2026, you will no longer be able to access the Amazon Web Services DMS Fleet
        Advisor; console or Amazon Web Services DMS Fleet Advisor; resources. For more information, see Amazon Web
        Services DMS Fleet Advisor end of support. Starts the analysis of up to 20 source databases to recommend target
        engines for each source database. This is a batch version of StartRecommendations. The result of analysis of
        each source database is reported individually in the response. Because the batch request can result in a
        combination of successful and unsuccessful actions, you should check for batch errors even when the call returns
        an HTTP status code of 200.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#BatchStartRecommendations"),
            headers=[
                param[XAmzTargetBatchStartRecommendationsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=batch_start_recommendations_error_mapper,
            request_options=request_options,
        )

    def cancel_replication_task_assessment_run(
        self,
        x_amz_target: XAmzTargetCancelReplicationTaskAssessmentRunOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CancelReplicationTaskAssessmentRunErrorBody]:
        """Cancels a single premigration assessment run. This operation prevents any individual assessments from running
        if they haven't started running. It also attempts to cancel any individual assessments that are currently
        running.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CancelReplicationTaskAssessmentRun"),
            headers=[
                param[XAmzTargetCancelReplicationTaskAssessmentRunOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=cancel_replication_task_assessment_run_error_mapper,
            request_options=request_options,
        )

    def create_endpoint(
        self, x_amz_target: XAmzTargetCreateEndpointOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, CreateEndpointErrorBody]:
        """Creates an endpoint using the provided settings. For a MySQL source or target endpoint, don't explicitly
        specify the database using the DatabaseName request parameter on the CreateEndpoint API call. Specifying
        DatabaseName when you create a MySQL endpoint replicates all the task tables to this single database. For MySQL
        endpoints, you specify the database only when you specify the schema in the table-mapping rules of the DMS task.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateEndpoint"),
            headers=[
                param[XAmzTargetCreateEndpointOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_endpoint_error_mapper,
            request_options=request_options,
        )

    def create_event_subscription(
        self,
        x_amz_target: XAmzTargetCreateEventSubscriptionOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateEventSubscriptionErrorBody]:
        """Creates an DMS event notification subscription. You can specify the type of source (SourceType) you want to
        be notified of, provide a list of DMS source IDs (SourceIds) that triggers the events, and provide a list of
        event categories (EventCategories) for events you want to be notified of. If you specify both the SourceType and
        SourceIds, such as SourceType = replication-instance and SourceIdentifier = my-replinstance, you will be
        notified of all the replication instance events for the specified source. If you specify a SourceType but don't
        specify a SourceIdentifier, you receive notice of the events for that source type for all your DMS sources. If
        you don't specify either SourceType nor SourceIdentifier, you will be notified of events generated from all DMS
        sources belonging to your customer account. For more information about DMS events, see Working with Events and
        Notifications in the Database Migration Service User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateEventSubscription"),
            headers=[
                param[XAmzTargetCreateEventSubscriptionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_event_subscription_error_mapper,
            request_options=request_options,
        )

    def create_fleet_advisor_collector(
        self,
        x_amz_target: XAmzTargetCreateFleetAdvisorCollectorOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateFleetAdvisorCollectorErrorBody]:
        """End of support notice: On May 20, 2026, Amazon Web Services will end support for Amazon Web Services DMS
        Fleet Advisor;. After May 20, 2026, you will no longer be able to access the Amazon Web Services DMS Fleet
        Advisor; console or Amazon Web Services DMS Fleet Advisor; resources. For more information, see Amazon Web
        Services DMS Fleet Advisor end of support. Creates a Fleet Advisor collector using the specified parameters.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateFleetAdvisorCollector"),
            headers=[
                param[XAmzTargetCreateFleetAdvisorCollectorOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_fleet_advisor_collector_error_mapper,
            request_options=request_options,
        )

    def create_replication_instance(
        self,
        x_amz_target: XAmzTargetCreateReplicationInstanceOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateReplicationInstanceErrorBody]:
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
            error_mapper=create_replication_instance_error_mapper,
            request_options=request_options,
        )

    def create_replication_subnet_group(
        self,
        x_amz_target: XAmzTargetCreateReplicationSubnetGroupOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateReplicationSubnetGroupErrorBody]:
        """Creates a replication subnet group given a list of the subnet IDs in a VPC. The VPC needs to have at least
        one subnet in at least two availability zones in the Amazon Web Services Region, otherwise the service will
        throw a ReplicationSubnetGroupDoesNotCoverEnoughAZs exception. If a replication subnet group exists in your
        Amazon Web Services account, the CreateReplicationSubnetGroup action returns the following error message: The
        Replication Subnet Group already exists. In this case, delete the existing replication subnet group. To do so,
        use the DeleteReplicationSubnetGroup action. Optionally, choose Subnet groups in the DMS console, then choose
        your subnet group. Next, choose Delete from Actions.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateReplicationSubnetGroup"),
            headers=[
                param[XAmzTargetCreateReplicationSubnetGroupOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_replication_subnet_group_error_mapper,
            request_options=request_options,
        )

    def create_replication_task(
        self, x_amz_target: XAmzTargetCreateReplicationTaskOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, CreateReplicationTaskErrorBody]:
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
            error_mapper=create_replication_task_error_mapper,
            request_options=request_options,
        )

    def delete_certificate(
        self, x_amz_target: XAmzTargetDeleteCertificateOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteCertificateErrorBody]:
        """Deletes the specified certificate.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteCertificate"),
            headers=[
                param[XAmzTargetDeleteCertificateOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_certificate_error_mapper,
            request_options=request_options,
        )

    def delete_connection(
        self, x_amz_target: XAmzTargetDeleteConnectionOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteConnectionErrorBody]:
        """Deletes the connection between a replication instance and an endpoint.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteConnection"),
            headers=[
                param[XAmzTargetDeleteConnectionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_connection_error_mapper,
            request_options=request_options,
        )

    def delete_endpoint(
        self, x_amz_target: XAmzTargetDeleteEndpointOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteEndpointErrorBody]:
        """Deletes the specified endpoint. All tasks associated with the endpoint must be deleted before you can delete
        the endpoint.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteEndpoint"),
            headers=[
                param[XAmzTargetDeleteEndpointOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_endpoint_error_mapper,
            request_options=request_options,
        )

    def delete_event_subscription(
        self,
        x_amz_target: XAmzTargetDeleteEventSubscriptionOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteEventSubscriptionErrorBody]:
        """Deletes an DMS event subscription.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteEventSubscription"),
            headers=[
                param[XAmzTargetDeleteEventSubscriptionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_event_subscription_error_mapper,
            request_options=request_options,
        )

    def delete_fleet_advisor_collector(
        self,
        x_amz_target: XAmzTargetDeleteFleetAdvisorCollectorOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteFleetAdvisorCollectorErrorBody]:
        """End of support notice: On May 20, 2026, Amazon Web Services will end support for Amazon Web Services DMS
        Fleet Advisor;. After May 20, 2026, you will no longer be able to access the Amazon Web Services DMS Fleet
        Advisor; console or Amazon Web Services DMS Fleet Advisor; resources. For more information, see Amazon Web
        Services DMS Fleet Advisor end of support. Deletes the specified Fleet Advisor collector.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteFleetAdvisorCollector"),
            headers=[
                param[XAmzTargetDeleteFleetAdvisorCollectorOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_fleet_advisor_collector_error_mapper,
            request_options=request_options,
        )

    def delete_fleet_advisor_databases(
        self,
        x_amz_target: XAmzTargetDeleteFleetAdvisorDatabasesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteFleetAdvisorDatabasesErrorBody]:
        """End of support notice: On May 20, 2026, Amazon Web Services will end support for Amazon Web Services DMS
        Fleet Advisor;. After May 20, 2026, you will no longer be able to access the Amazon Web Services DMS Fleet
        Advisor; console or Amazon Web Services DMS Fleet Advisor; resources. For more information, see Amazon Web
        Services DMS Fleet Advisor end of support. Deletes the specified Fleet Advisor collector databases.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteFleetAdvisorDatabases"),
            headers=[
                param[XAmzTargetDeleteFleetAdvisorDatabasesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_fleet_advisor_databases_error_mapper,
            request_options=request_options,
        )

    def delete_replication_instance(
        self,
        x_amz_target: XAmzTargetDeleteReplicationInstanceOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteReplicationInstanceErrorBody]:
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
            error_mapper=delete_replication_instance_error_mapper,
            request_options=request_options,
        )

    def delete_replication_subnet_group(
        self,
        x_amz_target: XAmzTargetDeleteReplicationSubnetGroupOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteReplicationSubnetGroupErrorBody]:
        """Deletes a subnet group.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteReplicationSubnetGroup"),
            headers=[
                param[XAmzTargetDeleteReplicationSubnetGroupOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_replication_subnet_group_error_mapper,
            request_options=request_options,
        )

    def delete_replication_task(
        self, x_amz_target: XAmzTargetDeleteReplicationTaskOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteReplicationTaskErrorBody]:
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
            error_mapper=delete_replication_task_error_mapper,
            request_options=request_options,
        )

    def delete_replication_task_assessment_run(
        self,
        x_amz_target: XAmzTargetDeleteReplicationTaskAssessmentRunOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteReplicationTaskAssessmentRunErrorBody]:
        """Deletes the record of a single premigration assessment run. This operation removes all metadata that DMS
        maintains about this assessment run. However, the operation leaves untouched all information about this
        assessment run that is stored in your Amazon S3 bucket.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteReplicationTaskAssessmentRun"),
            headers=[
                param[XAmzTargetDeleteReplicationTaskAssessmentRunOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_replication_task_assessment_run_error_mapper,
            request_options=request_options,
        )

    def describe_account_attributes(
        self,
        x_amz_target: XAmzTargetDescribeAccountAttributesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Lists all of the DMS attributes for a customer account. These attributes include DMS quotas for the account
        and a unique account identifier in a particular DMS region. DMS quotas include a list of resource quotas
        supported by the account, such as the number of replication instances allowed. The description for each resource
        quota, includes the quota name, current usage toward that quota, and the quota's maximum value. DMS uses the
        unique account identifier to name each artifact used by DMS in the given region. This command does not take any
        parameters.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeAccountAttributes"),
            headers=[
                param[XAmzTargetDescribeAccountAttributesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def describe_applicable_individual_assessments(
        self,
        x_amz_target: XAmzTargetDescribeApplicableIndividualAssessmentsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeApplicableIndividualAssessmentsErrorBody]:
        """Provides a list of individual assessments that you can specify for a new premigration assessment run, given
        one or more parameters. If you specify an existing migration task, this operation provides the default
        individual assessments you can specify for that task. Otherwise, the specified parameters model elements of a
        possible migration task on which to base a premigration assessment run. To use these migration task modeling
        parameters, you must specify an existing replication instance, a source database engine, a target database
        engine, and a migration type. This combination of parameters potentially limits the default individual
        assessments available for an assessment run created for a corresponding migration task. If you specify no
        parameters, this operation provides a list of all possible individual assessments that you can specify for an
        assessment run. If you specify any one of the task modeling parameters, you must specify all of them or the
        operation cannot provide a list of individual assessments. The only parameter that you can specify alone is for
        an existing migration task. The specified task definition then determines the default list of individual
        assessments that yo

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeApplicableIndividualAssessments"),
            headers=[
                param[XAmzTargetDescribeApplicableIndividualAssessmentsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_applicable_individual_assessments_error_mapper,
            request_options=request_options,
        )

    def describe_certificates(
        self, x_amz_target: XAmzTargetDescribeCertificatesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeCertificatesErrorBody]:
        """Provides a description of the certificate.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeCertificates"),
            headers=[
                param[XAmzTargetDescribeCertificatesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_certificates_error_mapper,
            request_options=request_options,
        )

    def describe_connections(
        self, x_amz_target: XAmzTargetDescribeConnectionsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeConnectionsErrorBody]:
        """Describes the status of the connections that have been made between the replication instance and an endpoint.
        Connections are created when you test an endpoint.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeConnections"),
            headers=[
                param[XAmzTargetDescribeConnectionsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_connections_error_mapper,
            request_options=request_options,
        )

    def describe_endpoint_settings(
        self,
        x_amz_target: XAmzTargetDescribeEndpointSettingsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Returns information about the possible endpoint settings available when you create an endpoint for a specific
        database engine.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeEndpointSettings"),
            headers=[
                param[XAmzTargetDescribeEndpointSettingsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def describe_endpoint_types(
        self, x_amz_target: XAmzTargetDescribeEndpointTypesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, RawError]:
        """Returns information about the type of endpoints available.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeEndpointTypes"),
            headers=[
                param[XAmzTargetDescribeEndpointTypesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def describe_endpoints(
        self, x_amz_target: XAmzTargetDescribeEndpointsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeEndpointsErrorBody]:
        """Returns information about the endpoints for your account in the current region.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeEndpoints"),
            headers=[
                param[XAmzTargetDescribeEndpointsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_endpoints_error_mapper,
            request_options=request_options,
        )

    def describe_event_categories(
        self,
        x_amz_target: XAmzTargetDescribeEventCategoriesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Lists categories for all event source types, or, if specified, for a specified source type. You can see a
        list of the event categories and source types in Working with Events and Notifications in the Database Migration
        Service User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeEventCategories"),
            headers=[
                param[XAmzTargetDescribeEventCategoriesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def describe_event_subscriptions(
        self,
        x_amz_target: XAmzTargetDescribeEventSubscriptionsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeEventSubscriptionsErrorBody]:
        """Lists all the event subscriptions for a customer account. The description of a subscription includes
        SubscriptionName, SNSTopicARN, CustomerID, SourceType, SourceID, CreationTime, and Status. If you specify
        SubscriptionName, this action lists the description for that subscription.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeEventSubscriptions"),
            headers=[
                param[XAmzTargetDescribeEventSubscriptionsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_event_subscriptions_error_mapper,
            request_options=request_options,
        )

    def describe_events(
        self, x_amz_target: XAmzTargetDescribeEventsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, RawError]:
        """Lists events for a given source identifier and source type. You can also specify a start and end time. For
        more information on DMS events, see Working with Events and Notifications in the Database Migration Service User
        Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeEvents"),
            headers=[
                param[XAmzTargetDescribeEventsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def describe_fleet_advisor_collectors(
        self,
        x_amz_target: XAmzTargetDescribeFleetAdvisorCollectorsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeFleetAdvisorCollectorsErrorBody]:
        """End of support notice: On May 20, 2026, Amazon Web Services will end support for Amazon Web Services DMS
        Fleet Advisor;. After May 20, 2026, you will no longer be able to access the Amazon Web Services DMS Fleet
        Advisor; console or Amazon Web Services DMS Fleet Advisor; resources. For more information, see Amazon Web
        Services DMS Fleet Advisor end of support. Returns a list of the Fleet Advisor collectors in your account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeFleetAdvisorCollectors"),
            headers=[
                param[XAmzTargetDescribeFleetAdvisorCollectorsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_fleet_advisor_collectors_error_mapper,
            request_options=request_options,
        )

    def describe_fleet_advisor_databases(
        self,
        x_amz_target: XAmzTargetDescribeFleetAdvisorDatabasesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeFleetAdvisorDatabasesErrorBody]:
        """End of support notice: On May 20, 2026, Amazon Web Services will end support for Amazon Web Services DMS
        Fleet Advisor;. After May 20, 2026, you will no longer be able to access the Amazon Web Services DMS Fleet
        Advisor; console or Amazon Web Services DMS Fleet Advisor; resources. For more information, see Amazon Web
        Services DMS Fleet Advisor end of support. Returns a list of Fleet Advisor databases in your account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeFleetAdvisorDatabases"),
            headers=[
                param[XAmzTargetDescribeFleetAdvisorDatabasesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_fleet_advisor_databases_error_mapper,
            request_options=request_options,
        )

    def describe_fleet_advisor_lsa_analysis(
        self,
        x_amz_target: XAmzTargetDescribeFleetAdvisorLsaAnalysisOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeFleetAdvisorLsaAnalysisErrorBody]:
        """End of support notice: On May 20, 2026, Amazon Web Services will end support for Amazon Web Services DMS
        Fleet Advisor;. After May 20, 2026, you will no longer be able to access the Amazon Web Services DMS Fleet
        Advisor; console or Amazon Web Services DMS Fleet Advisor; resources. For more information, see Amazon Web
        Services DMS Fleet Advisor end of support. Provides descriptions of large-scale assessment (LSA) analyses
        produced by your Fleet Advisor collectors.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeFleetAdvisorLsaAnalysis"),
            headers=[
                param[XAmzTargetDescribeFleetAdvisorLsaAnalysisOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_fleet_advisor_lsa_analysis_error_mapper,
            request_options=request_options,
        )

    def describe_fleet_advisor_schema_object_summary(
        self,
        x_amz_target: XAmzTargetDescribeFleetAdvisorSchemaObjectSummaryOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeFleetAdvisorSchemaObjectSummaryErrorBody]:
        """End of support notice: On May 20, 2026, Amazon Web Services will end support for Amazon Web Services DMS
        Fleet Advisor;. After May 20, 2026, you will no longer be able to access the Amazon Web Services DMS Fleet
        Advisor; console or Amazon Web Services DMS Fleet Advisor; resources. For more information, see Amazon Web
        Services DMS Fleet Advisor end of support. Provides descriptions of the schemas discovered by your Fleet Advisor
        collectors.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeFleetAdvisorSchemaObjectSummary"),
            headers=[
                param[XAmzTargetDescribeFleetAdvisorSchemaObjectSummaryOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_fleet_advisor_schema_object_summary_error_mapper,
            request_options=request_options,
        )

    def describe_fleet_advisor_schemas(
        self,
        x_amz_target: XAmzTargetDescribeFleetAdvisorSchemasOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeFleetAdvisorSchemasErrorBody]:
        """End of support notice: On May 20, 2026, Amazon Web Services will end support for Amazon Web Services DMS
        Fleet Advisor;. After May 20, 2026, you will no longer be able to access the Amazon Web Services DMS Fleet
        Advisor; console or Amazon Web Services DMS Fleet Advisor; resources. For more information, see Amazon Web
        Services DMS Fleet Advisor end of support. Returns a list of schemas detected by Fleet Advisor Collectors in
        your account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeFleetAdvisorSchemas"),
            headers=[
                param[XAmzTargetDescribeFleetAdvisorSchemasOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_fleet_advisor_schemas_error_mapper,
            request_options=request_options,
        )

    def describe_orderable_replication_instances(
        self,
        x_amz_target: XAmzTargetDescribeOrderableReplicationInstancesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Returns information about the replication instance types that can be created in the specified region.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeOrderableReplicationInstances"),
            headers=[
                param[XAmzTargetDescribeOrderableReplicationInstancesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def describe_pending_maintenance_actions(
        self,
        x_amz_target: XAmzTargetDescribePendingMaintenanceActionsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribePendingMaintenanceActionsErrorBody]:
        """Returns a list of upcoming maintenance events for replication instances in your account in the current
        Region.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribePendingMaintenanceActions"),
            headers=[
                param[XAmzTargetDescribePendingMaintenanceActionsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_pending_maintenance_actions_error_mapper,
            request_options=request_options,
        )

    def describe_recommendation_limitations(
        self,
        x_amz_target: XAmzTargetDescribeRecommendationLimitationsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeRecommendationLimitationsErrorBody]:
        """End of support notice: On May 20, 2026, Amazon Web Services will end support for Amazon Web Services DMS
        Fleet Advisor;. After May 20, 2026, you will no longer be able to access the Amazon Web Services DMS Fleet
        Advisor; console or Amazon Web Services DMS Fleet Advisor; resources. For more information, see Amazon Web
        Services DMS Fleet Advisor end of support. Returns a paginated list of limitations for recommendations of target
        Amazon Web Services engines.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeRecommendationLimitations"),
            headers=[
                param[XAmzTargetDescribeRecommendationLimitationsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_recommendation_limitations_error_mapper,
            request_options=request_options,
        )

    def describe_recommendations(
        self,
        x_amz_target: XAmzTargetDescribeRecommendationsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeRecommendationsErrorBody]:
        """End of support notice: On May 20, 2026, Amazon Web Services will end support for Amazon Web Services DMS
        Fleet Advisor;. After May 20, 2026, you will no longer be able to access the Amazon Web Services DMS Fleet
        Advisor; console or Amazon Web Services DMS Fleet Advisor; resources. For more information, see Amazon Web
        Services DMS Fleet Advisor end of support. Returns a paginated list of target engine recommendations for your
        source databases.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeRecommendations"),
            headers=[
                param[XAmzTargetDescribeRecommendationsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_recommendations_error_mapper,
            request_options=request_options,
        )

    def describe_refresh_schemas_status(
        self,
        x_amz_target: XAmzTargetDescribeRefreshSchemasStatusOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeRefreshSchemasStatusErrorBody]:
        """Returns the status of the RefreshSchemas operation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeRefreshSchemasStatus"),
            headers=[
                param[XAmzTargetDescribeRefreshSchemasStatusOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_refresh_schemas_status_error_mapper,
            request_options=request_options,
        )

    def describe_replication_instance_task_logs(
        self,
        x_amz_target: XAmzTargetDescribeReplicationInstanceTaskLogsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeReplicationInstanceTaskLogsErrorBody]:
        """Returns information about the task logs for the specified task.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeReplicationInstanceTaskLogs"),
            headers=[
                param[XAmzTargetDescribeReplicationInstanceTaskLogsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_replication_instance_task_logs_error_mapper,
            request_options=request_options,
        )

    def describe_replication_instances(
        self,
        x_amz_target: XAmzTargetDescribeReplicationInstancesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeReplicationInstancesErrorBody]:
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
            error_mapper=describe_replication_instances_error_mapper,
            request_options=request_options,
        )

    def describe_replication_subnet_groups(
        self,
        x_amz_target: XAmzTargetDescribeReplicationSubnetGroupsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeReplicationSubnetGroupsErrorBody]:
        """Returns information about the replication subnet groups.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeReplicationSubnetGroups"),
            headers=[
                param[XAmzTargetDescribeReplicationSubnetGroupsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_replication_subnet_groups_error_mapper,
            request_options=request_options,
        )

    def describe_replication_task_assessment_results(
        self,
        x_amz_target: XAmzTargetDescribeReplicationTaskAssessmentResultsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeReplicationTaskAssessmentResultsErrorBody]:
        """Returns the task assessment results from the Amazon S3 bucket that DMS creates in your Amazon Web Services
        account. This action always returns the latest results. For more information about DMS task assessments, see
        Creating a task assessment report in the Database Migration Service User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeReplicationTaskAssessmentResults"),
            headers=[
                param[XAmzTargetDescribeReplicationTaskAssessmentResultsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_replication_task_assessment_results_error_mapper,
            request_options=request_options,
        )

    def describe_replication_task_assessment_runs(
        self,
        x_amz_target: XAmzTargetDescribeReplicationTaskAssessmentRunsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeReplicationTaskAssessmentRunsErrorBody]:
        """Returns a paginated list of premigration assessment runs based on filter settings. These filter settings can
        specify a combination of premigration assessment runs, migration tasks, replication instances, and assessment
        run status values. This operation doesn't return information about individual assessments. For this information,
        see the DescribeReplicationTaskIndividualAssessments operation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeReplicationTaskAssessmentRuns"),
            headers=[
                param[XAmzTargetDescribeReplicationTaskAssessmentRunsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_replication_task_assessment_runs_error_mapper,
            request_options=request_options,
        )

    def describe_replication_task_individual_assessments(
        self,
        x_amz_target: XAmzTargetDescribeReplicationTaskIndividualAssessmentsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeReplicationTaskIndividualAssessmentsErrorBody]:
        """Returns a paginated list of individual assessments based on filter settings. These filter settings can
        specify a combination of premigration assessment runs, migration tasks, and assessment status values.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeReplicationTaskIndividualAssessments"),
            headers=[
                param[XAmzTargetDescribeReplicationTaskIndividualAssessmentsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_replication_task_individual_assessments_error_mapper,
            request_options=request_options,
        )

    def describe_replication_tasks(
        self,
        x_amz_target: XAmzTargetDescribeReplicationTasksOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeReplicationTasksErrorBody]:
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
            error_mapper=describe_replication_tasks_error_mapper,
            request_options=request_options,
        )

    def describe_schemas(
        self, x_amz_target: XAmzTargetDescribeSchemasOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeSchemasErrorBody]:
        """Returns information about the schema for the specified endpoint.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeSchemas"),
            headers=[
                param[XAmzTargetDescribeSchemasOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_schemas_error_mapper,
            request_options=request_options,
        )

    def describe_table_statistics(
        self,
        x_amz_target: XAmzTargetDescribeTableStatisticsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeTableStatisticsErrorBody]:
        """Returns table statistics on the database migration task, including table name, rows inserted, rows updated,
        and rows deleted. Note that the "last updated" column the DMS console only indicates the time that DMS last
        updated the table statistics record for a table. It does not indicate the time of the last update to the table.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeTableStatistics"),
            headers=[
                param[XAmzTargetDescribeTableStatisticsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_table_statistics_error_mapper,
            request_options=request_options,
        )

    def import_certificate(
        self, x_amz_target: XAmzTargetImportCertificateOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ImportCertificateErrorBody]:
        """Uploads the specified certificate.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ImportCertificate"),
            headers=[
                param[XAmzTargetImportCertificateOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=import_certificate_error_mapper,
            request_options=request_options,
        )

    def list_tags_for_resource(
        self, x_amz_target: XAmzTargetListTagsForResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListTagsForResourceErrorBody]:
        """Lists all metadata tags attached to an DMS resource, including replication instance, endpoint, subnet group,
        and migration task. For more information, see Tag data type description.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListTagsForResource"),
            headers=[
                param[XAmzTargetListTagsForResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_tags_for_resource_error_mapper,
            request_options=request_options,
        )

    def modify_endpoint(
        self, x_amz_target: XAmzTargetModifyEndpointOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ModifyEndpointErrorBody]:
        """Modifies the specified endpoint. For a MySQL source or target endpoint, don't explicitly specify the database
        using the DatabaseName request parameter on the ModifyEndpoint API call. Specifying DatabaseName when you modify
        a MySQL endpoint replicates all the task tables to this single database. For MySQL endpoints, you specify the
        database only when you specify the schema in the table-mapping rules of the DMS task.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ModifyEndpoint"),
            headers=[
                param[XAmzTargetModifyEndpointOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=modify_endpoint_error_mapper,
            request_options=request_options,
        )

    def modify_event_subscription(
        self,
        x_amz_target: XAmzTargetModifyEventSubscriptionOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ModifyEventSubscriptionErrorBody]:
        """Modifies an existing DMS event notification subscription.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ModifyEventSubscription"),
            headers=[
                param[XAmzTargetModifyEventSubscriptionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=modify_event_subscription_error_mapper,
            request_options=request_options,
        )

    def modify_replication_instance(
        self,
        x_amz_target: XAmzTargetModifyReplicationInstanceOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ModifyReplicationInstanceErrorBody]:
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
            error_mapper=modify_replication_instance_error_mapper,
            request_options=request_options,
        )

    def modify_replication_subnet_group(
        self,
        x_amz_target: XAmzTargetModifyReplicationSubnetGroupOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ModifyReplicationSubnetGroupErrorBody]:
        """Modifies the settings for the specified replication subnet group.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ModifyReplicationSubnetGroup"),
            headers=[
                param[XAmzTargetModifyReplicationSubnetGroupOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=modify_replication_subnet_group_error_mapper,
            request_options=request_options,
        )

    def modify_replication_task(
        self, x_amz_target: XAmzTargetModifyReplicationTaskOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ModifyReplicationTaskErrorBody]:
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
            error_mapper=modify_replication_task_error_mapper,
            request_options=request_options,
        )

    def move_replication_task(
        self, x_amz_target: XAmzTargetMoveReplicationTaskOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, MoveReplicationTaskErrorBody]:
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
            error_mapper=move_replication_task_error_mapper,
            request_options=request_options,
        )

    def reboot_replication_instance(
        self,
        x_amz_target: XAmzTargetRebootReplicationInstanceOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RebootReplicationInstanceErrorBody]:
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
            error_mapper=reboot_replication_instance_error_mapper,
            request_options=request_options,
        )

    def refresh_schemas(
        self, x_amz_target: XAmzTargetRefreshSchemasOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, RefreshSchemasErrorBody]:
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
            error_mapper=refresh_schemas_error_mapper,
            request_options=request_options,
        )

    def reload_tables(
        self, x_amz_target: XAmzTargetReloadTablesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ReloadTablesErrorBody]:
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
            error_mapper=reload_tables_error_mapper,
            request_options=request_options,
        )

    def remove_tags_from_resource(
        self,
        x_amz_target: XAmzTargetRemoveTagsFromResourceOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RemoveTagsFromResourceErrorBody]:
        """Removes metadata tags from an DMS resource, including replication instance, endpoint, subnet group, and
        migration task. For more information, see Tag data type description.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#RemoveTagsFromResource"),
            headers=[
                param[XAmzTargetRemoveTagsFromResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=remove_tags_from_resource_error_mapper,
            request_options=request_options,
        )

    def run_fleet_advisor_lsa_analysis(
        self,
        x_amz_target: XAmzTargetRunFleetAdvisorLsaAnalysisOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RunFleetAdvisorLsaAnalysisErrorBody]:
        """End of support notice: On May 20, 2026, Amazon Web Services will end support for Amazon Web Services DMS
        Fleet Advisor;. After May 20, 2026, you will no longer be able to access the Amazon Web Services DMS Fleet
        Advisor; console or Amazon Web Services DMS Fleet Advisor; resources. For more information, see Amazon Web
        Services DMS Fleet Advisor end of support. Runs large-scale assessment (LSA) analysis on every Fleet Advisor
        collector in your account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#RunFleetAdvisorLsaAnalysis"),
            headers=[
                param[XAmzTargetRunFleetAdvisorLsaAnalysisOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=run_fleet_advisor_lsa_analysis_error_mapper,
            request_options=request_options,
        )

    def start_recommendations(
        self, x_amz_target: XAmzTargetStartRecommendationsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, StartRecommendationsErrorBody]:
        """End of support notice: On May 20, 2026, Amazon Web Services will end support for Amazon Web Services DMS
        Fleet Advisor;. After May 20, 2026, you will no longer be able to access the Amazon Web Services DMS Fleet
        Advisor; console or Amazon Web Services DMS Fleet Advisor; resources. For more information, see Amazon Web
        Services DMS Fleet Advisor end of support. Starts the analysis of your source database to provide
        recommendations of target engines. You can create recommendations for multiple source databases using
        BatchStartRecommendations.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#StartRecommendations"),
            headers=[
                param[XAmzTargetStartRecommendationsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=start_recommendations_error_mapper,
            request_options=request_options,
        )

    def start_replication_task(
        self, x_amz_target: XAmzTargetStartReplicationTaskOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, StartReplicationTaskErrorBody]:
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
            error_mapper=start_replication_task_error_mapper,
            request_options=request_options,
        )

    def start_replication_task_assessment(
        self,
        x_amz_target: XAmzTargetStartReplicationTaskAssessmentOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, StartReplicationTaskAssessmentErrorBody]:
        """Starts the replication task assessment for unsupported data types in the source database. You can only use
        this operation for a task if the following conditions are true: The task must be in the stopped state. The task
        must have successful connections to the source and target. If either of these conditions are not met, an
        InvalidResourceStateFault error will result. For information about DMS task assessments, see Creating a task
        assessment report in the Database Migration Service User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#StartReplicationTaskAssessment"),
            headers=[
                param[XAmzTargetStartReplicationTaskAssessmentOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=start_replication_task_assessment_error_mapper,
            request_options=request_options,
        )

    def start_replication_task_assessment_run(
        self,
        x_amz_target: XAmzTargetStartReplicationTaskAssessmentRunOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, StartReplicationTaskAssessmentRunErrorBody]:
        """Starts a new premigration assessment run for one or more individual assessments of a migration task. The
        assessments that you can specify depend on the source and target database engine and the migration type defined
        for the given task. To run this operation, your migration task must already be created. After you run this
        operation, you can review the status of each individual assessment. You can also run the migration task manually
        after the assessment run and its individual assessments complete.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#StartReplicationTaskAssessmentRun"),
            headers=[
                param[XAmzTargetStartReplicationTaskAssessmentRunOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=start_replication_task_assessment_run_error_mapper,
            request_options=request_options,
        )

    def stop_replication_task(
        self, x_amz_target: XAmzTargetStopReplicationTaskOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, StopReplicationTaskErrorBody]:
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
            error_mapper=stop_replication_task_error_mapper,
            request_options=request_options,
        )

    def test_connection(
        self, x_amz_target: XAmzTargetTestConnectionOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, TestConnectionErrorBody]:
        """Tests the connection between the replication instance and the endpoint.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#TestConnection"),
            headers=[
                param[XAmzTargetTestConnectionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=test_connection_error_mapper,
            request_options=request_options,
        )

    def update_subscriptions_to_event_bridge(
        self,
        x_amz_target: XAmzTargetUpdateSubscriptionsToEventBridgeOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateSubscriptionsToEventBridgeErrorBody]:
        """Migrates 10 active and enabled Amazon SNS subscriptions at a time and converts them to corresponding Amazon
        EventBridge rules. By default, this operation migrates subscriptions only when all your replication instance
        versions are 3.4.5 or higher. If any replication instances are from versions earlier than 3.4.5, the operation
        raises an error and tells you to upgrade these instances to version 3.4.5 or higher. To enable migration
        regardless of version, set the Force option to true. However, if you don't upgrade instances earlier than
        version 3.4.5, some types of events might not be available when you use Amazon EventBridge. To call this
        operation, make sure that you have certain permissions added to your user account. For more information, see
        Migrating event subscriptions to Amazon EventBridge in the Amazon Web Services Database Migration Service User
        Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateSubscriptionsToEventBridge"),
            headers=[
                param[XAmzTargetUpdateSubscriptionsToEventBridgeOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_subscriptions_to_event_bridge_error_mapper,
            request_options=request_options,
        )


class AsyncAwsDatabaseMigrationServiceWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def add_tags_to_resource(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, AddTagsToResourceErrorBody]:
        """Adds metadata tags to an DMS resource, including replication instance, endpoint, subnet group, and migration
        task. These tags can also be used with cost allocation reporting to track cost associated with DMS resources, or
        used in a Condition statement in an IAM policy for DMS. For more information, see Tag data type description.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#AddTagsToResource"),
            headers=[param[XAmzTargetOrStr]("X-Amz-Target", x_amz_target), param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=add_tags_to_resource_error_mapper,
            request_options=request_options,
        )

    async def apply_pending_maintenance_action(
        self,
        x_amz_target: XAmzTargetApplyPendingMaintenanceActionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ApplyPendingMaintenanceActionErrorBody]:
        """Applies a pending maintenance action to a resource (for example, to a replication instance).

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ApplyPendingMaintenanceAction"),
            headers=[
                param[XAmzTargetApplyPendingMaintenanceActionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=apply_pending_maintenance_action_error_mapper,
            request_options=request_options,
        )

    async def batch_start_recommendations(
        self,
        x_amz_target: XAmzTargetBatchStartRecommendationsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, BatchStartRecommendationsErrorBody]:
        """End of support notice: On May 20, 2026, Amazon Web Services will end support for Amazon Web Services DMS
        Fleet Advisor;. After May 20, 2026, you will no longer be able to access the Amazon Web Services DMS Fleet
        Advisor; console or Amazon Web Services DMS Fleet Advisor; resources. For more information, see Amazon Web
        Services DMS Fleet Advisor end of support. Starts the analysis of up to 20 source databases to recommend target
        engines for each source database. This is a batch version of StartRecommendations. The result of analysis of
        each source database is reported individually in the response. Because the batch request can result in a
        combination of successful and unsuccessful actions, you should check for batch errors even when the call returns
        an HTTP status code of 200.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#BatchStartRecommendations"),
            headers=[
                param[XAmzTargetBatchStartRecommendationsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=batch_start_recommendations_error_mapper,
            request_options=request_options,
        )

    async def cancel_replication_task_assessment_run(
        self,
        x_amz_target: XAmzTargetCancelReplicationTaskAssessmentRunOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CancelReplicationTaskAssessmentRunErrorBody]:
        """Cancels a single premigration assessment run. This operation prevents any individual assessments from running
        if they haven't started running. It also attempts to cancel any individual assessments that are currently
        running.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CancelReplicationTaskAssessmentRun"),
            headers=[
                param[XAmzTargetCancelReplicationTaskAssessmentRunOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=cancel_replication_task_assessment_run_error_mapper,
            request_options=request_options,
        )

    async def create_endpoint(
        self, x_amz_target: XAmzTargetCreateEndpointOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, CreateEndpointErrorBody]:
        """Creates an endpoint using the provided settings. For a MySQL source or target endpoint, don't explicitly
        specify the database using the DatabaseName request parameter on the CreateEndpoint API call. Specifying
        DatabaseName when you create a MySQL endpoint replicates all the task tables to this single database. For MySQL
        endpoints, you specify the database only when you specify the schema in the table-mapping rules of the DMS task.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateEndpoint"),
            headers=[
                param[XAmzTargetCreateEndpointOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_endpoint_error_mapper,
            request_options=request_options,
        )

    async def create_event_subscription(
        self,
        x_amz_target: XAmzTargetCreateEventSubscriptionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateEventSubscriptionErrorBody]:
        """Creates an DMS event notification subscription. You can specify the type of source (SourceType) you want to
        be notified of, provide a list of DMS source IDs (SourceIds) that triggers the events, and provide a list of
        event categories (EventCategories) for events you want to be notified of. If you specify both the SourceType and
        SourceIds, such as SourceType = replication-instance and SourceIdentifier = my-replinstance, you will be
        notified of all the replication instance events for the specified source. If you specify a SourceType but don't
        specify a SourceIdentifier, you receive notice of the events for that source type for all your DMS sources. If
        you don't specify either SourceType nor SourceIdentifier, you will be notified of events generated from all DMS
        sources belonging to your customer account. For more information about DMS events, see Working with Events and
        Notifications in the Database Migration Service User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateEventSubscription"),
            headers=[
                param[XAmzTargetCreateEventSubscriptionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_event_subscription_error_mapper,
            request_options=request_options,
        )

    async def create_fleet_advisor_collector(
        self,
        x_amz_target: XAmzTargetCreateFleetAdvisorCollectorOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateFleetAdvisorCollectorErrorBody]:
        """End of support notice: On May 20, 2026, Amazon Web Services will end support for Amazon Web Services DMS
        Fleet Advisor;. After May 20, 2026, you will no longer be able to access the Amazon Web Services DMS Fleet
        Advisor; console or Amazon Web Services DMS Fleet Advisor; resources. For more information, see Amazon Web
        Services DMS Fleet Advisor end of support. Creates a Fleet Advisor collector using the specified parameters.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateFleetAdvisorCollector"),
            headers=[
                param[XAmzTargetCreateFleetAdvisorCollectorOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_fleet_advisor_collector_error_mapper,
            request_options=request_options,
        )

    async def create_replication_instance(
        self,
        x_amz_target: XAmzTargetCreateReplicationInstanceOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateReplicationInstanceErrorBody]:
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
            error_mapper=create_replication_instance_error_mapper,
            request_options=request_options,
        )

    async def create_replication_subnet_group(
        self,
        x_amz_target: XAmzTargetCreateReplicationSubnetGroupOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateReplicationSubnetGroupErrorBody]:
        """Creates a replication subnet group given a list of the subnet IDs in a VPC. The VPC needs to have at least
        one subnet in at least two availability zones in the Amazon Web Services Region, otherwise the service will
        throw a ReplicationSubnetGroupDoesNotCoverEnoughAZs exception. If a replication subnet group exists in your
        Amazon Web Services account, the CreateReplicationSubnetGroup action returns the following error message: The
        Replication Subnet Group already exists. In this case, delete the existing replication subnet group. To do so,
        use the DeleteReplicationSubnetGroup action. Optionally, choose Subnet groups in the DMS console, then choose
        your subnet group. Next, choose Delete from Actions.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateReplicationSubnetGroup"),
            headers=[
                param[XAmzTargetCreateReplicationSubnetGroupOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_replication_subnet_group_error_mapper,
            request_options=request_options,
        )

    async def create_replication_task(
        self,
        x_amz_target: XAmzTargetCreateReplicationTaskOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateReplicationTaskErrorBody]:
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
            error_mapper=create_replication_task_error_mapper,
            request_options=request_options,
        )

    async def delete_certificate(
        self,
        x_amz_target: XAmzTargetDeleteCertificateOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteCertificateErrorBody]:
        """Deletes the specified certificate.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteCertificate"),
            headers=[
                param[XAmzTargetDeleteCertificateOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_certificate_error_mapper,
            request_options=request_options,
        )

    async def delete_connection(
        self, x_amz_target: XAmzTargetDeleteConnectionOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteConnectionErrorBody]:
        """Deletes the connection between a replication instance and an endpoint.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteConnection"),
            headers=[
                param[XAmzTargetDeleteConnectionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_connection_error_mapper,
            request_options=request_options,
        )

    async def delete_endpoint(
        self, x_amz_target: XAmzTargetDeleteEndpointOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteEndpointErrorBody]:
        """Deletes the specified endpoint. All tasks associated with the endpoint must be deleted before you can delete
        the endpoint.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteEndpoint"),
            headers=[
                param[XAmzTargetDeleteEndpointOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_endpoint_error_mapper,
            request_options=request_options,
        )

    async def delete_event_subscription(
        self,
        x_amz_target: XAmzTargetDeleteEventSubscriptionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteEventSubscriptionErrorBody]:
        """Deletes an DMS event subscription.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteEventSubscription"),
            headers=[
                param[XAmzTargetDeleteEventSubscriptionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_event_subscription_error_mapper,
            request_options=request_options,
        )

    async def delete_fleet_advisor_collector(
        self,
        x_amz_target: XAmzTargetDeleteFleetAdvisorCollectorOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteFleetAdvisorCollectorErrorBody]:
        """End of support notice: On May 20, 2026, Amazon Web Services will end support for Amazon Web Services DMS
        Fleet Advisor;. After May 20, 2026, you will no longer be able to access the Amazon Web Services DMS Fleet
        Advisor; console or Amazon Web Services DMS Fleet Advisor; resources. For more information, see Amazon Web
        Services DMS Fleet Advisor end of support. Deletes the specified Fleet Advisor collector.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteFleetAdvisorCollector"),
            headers=[
                param[XAmzTargetDeleteFleetAdvisorCollectorOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_fleet_advisor_collector_error_mapper,
            request_options=request_options,
        )

    async def delete_fleet_advisor_databases(
        self,
        x_amz_target: XAmzTargetDeleteFleetAdvisorDatabasesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteFleetAdvisorDatabasesErrorBody]:
        """End of support notice: On May 20, 2026, Amazon Web Services will end support for Amazon Web Services DMS
        Fleet Advisor;. After May 20, 2026, you will no longer be able to access the Amazon Web Services DMS Fleet
        Advisor; console or Amazon Web Services DMS Fleet Advisor; resources. For more information, see Amazon Web
        Services DMS Fleet Advisor end of support. Deletes the specified Fleet Advisor collector databases.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteFleetAdvisorDatabases"),
            headers=[
                param[XAmzTargetDeleteFleetAdvisorDatabasesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_fleet_advisor_databases_error_mapper,
            request_options=request_options,
        )

    async def delete_replication_instance(
        self,
        x_amz_target: XAmzTargetDeleteReplicationInstanceOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteReplicationInstanceErrorBody]:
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
            error_mapper=delete_replication_instance_error_mapper,
            request_options=request_options,
        )

    async def delete_replication_subnet_group(
        self,
        x_amz_target: XAmzTargetDeleteReplicationSubnetGroupOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteReplicationSubnetGroupErrorBody]:
        """Deletes a subnet group.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteReplicationSubnetGroup"),
            headers=[
                param[XAmzTargetDeleteReplicationSubnetGroupOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_replication_subnet_group_error_mapper,
            request_options=request_options,
        )

    async def delete_replication_task(
        self,
        x_amz_target: XAmzTargetDeleteReplicationTaskOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteReplicationTaskErrorBody]:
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
            error_mapper=delete_replication_task_error_mapper,
            request_options=request_options,
        )

    async def delete_replication_task_assessment_run(
        self,
        x_amz_target: XAmzTargetDeleteReplicationTaskAssessmentRunOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteReplicationTaskAssessmentRunErrorBody]:
        """Deletes the record of a single premigration assessment run. This operation removes all metadata that DMS
        maintains about this assessment run. However, the operation leaves untouched all information about this
        assessment run that is stored in your Amazon S3 bucket.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteReplicationTaskAssessmentRun"),
            headers=[
                param[XAmzTargetDeleteReplicationTaskAssessmentRunOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_replication_task_assessment_run_error_mapper,
            request_options=request_options,
        )

    async def describe_account_attributes(
        self,
        x_amz_target: XAmzTargetDescribeAccountAttributesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Lists all of the DMS attributes for a customer account. These attributes include DMS quotas for the account
        and a unique account identifier in a particular DMS region. DMS quotas include a list of resource quotas
        supported by the account, such as the number of replication instances allowed. The description for each resource
        quota, includes the quota name, current usage toward that quota, and the quota's maximum value. DMS uses the
        unique account identifier to name each artifact used by DMS in the given region. This command does not take any
        parameters.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeAccountAttributes"),
            headers=[
                param[XAmzTargetDescribeAccountAttributesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def describe_applicable_individual_assessments(
        self,
        x_amz_target: XAmzTargetDescribeApplicableIndividualAssessmentsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeApplicableIndividualAssessmentsErrorBody]:
        """Provides a list of individual assessments that you can specify for a new premigration assessment run, given
        one or more parameters. If you specify an existing migration task, this operation provides the default
        individual assessments you can specify for that task. Otherwise, the specified parameters model elements of a
        possible migration task on which to base a premigration assessment run. To use these migration task modeling
        parameters, you must specify an existing replication instance, a source database engine, a target database
        engine, and a migration type. This combination of parameters potentially limits the default individual
        assessments available for an assessment run created for a corresponding migration task. If you specify no
        parameters, this operation provides a list of all possible individual assessments that you can specify for an
        assessment run. If you specify any one of the task modeling parameters, you must specify all of them or the
        operation cannot provide a list of individual assessments. The only parameter that you can specify alone is for
        an existing migration task. The specified task definition then determines the default list of individual
        assessments that yo

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeApplicableIndividualAssessments"),
            headers=[
                param[XAmzTargetDescribeApplicableIndividualAssessmentsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_applicable_individual_assessments_error_mapper,
            request_options=request_options,
        )

    async def describe_certificates(
        self,
        x_amz_target: XAmzTargetDescribeCertificatesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeCertificatesErrorBody]:
        """Provides a description of the certificate.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeCertificates"),
            headers=[
                param[XAmzTargetDescribeCertificatesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_certificates_error_mapper,
            request_options=request_options,
        )

    async def describe_connections(
        self,
        x_amz_target: XAmzTargetDescribeConnectionsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeConnectionsErrorBody]:
        """Describes the status of the connections that have been made between the replication instance and an endpoint.
        Connections are created when you test an endpoint.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeConnections"),
            headers=[
                param[XAmzTargetDescribeConnectionsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_connections_error_mapper,
            request_options=request_options,
        )

    async def describe_endpoint_settings(
        self,
        x_amz_target: XAmzTargetDescribeEndpointSettingsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Returns information about the possible endpoint settings available when you create an endpoint for a specific
        database engine.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeEndpointSettings"),
            headers=[
                param[XAmzTargetDescribeEndpointSettingsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def describe_endpoint_types(
        self,
        x_amz_target: XAmzTargetDescribeEndpointTypesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Returns information about the type of endpoints available.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeEndpointTypes"),
            headers=[
                param[XAmzTargetDescribeEndpointTypesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def describe_endpoints(
        self,
        x_amz_target: XAmzTargetDescribeEndpointsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeEndpointsErrorBody]:
        """Returns information about the endpoints for your account in the current region.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeEndpoints"),
            headers=[
                param[XAmzTargetDescribeEndpointsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_endpoints_error_mapper,
            request_options=request_options,
        )

    async def describe_event_categories(
        self,
        x_amz_target: XAmzTargetDescribeEventCategoriesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Lists categories for all event source types, or, if specified, for a specified source type. You can see a
        list of the event categories and source types in Working with Events and Notifications in the Database Migration
        Service User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeEventCategories"),
            headers=[
                param[XAmzTargetDescribeEventCategoriesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def describe_event_subscriptions(
        self,
        x_amz_target: XAmzTargetDescribeEventSubscriptionsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeEventSubscriptionsErrorBody]:
        """Lists all the event subscriptions for a customer account. The description of a subscription includes
        SubscriptionName, SNSTopicARN, CustomerID, SourceType, SourceID, CreationTime, and Status. If you specify
        SubscriptionName, this action lists the description for that subscription.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeEventSubscriptions"),
            headers=[
                param[XAmzTargetDescribeEventSubscriptionsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_event_subscriptions_error_mapper,
            request_options=request_options,
        )

    async def describe_events(
        self, x_amz_target: XAmzTargetDescribeEventsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, RawError]:
        """Lists events for a given source identifier and source type. You can also specify a start and end time. For
        more information on DMS events, see Working with Events and Notifications in the Database Migration Service User
        Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeEvents"),
            headers=[
                param[XAmzTargetDescribeEventsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def describe_fleet_advisor_collectors(
        self,
        x_amz_target: XAmzTargetDescribeFleetAdvisorCollectorsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeFleetAdvisorCollectorsErrorBody]:
        """End of support notice: On May 20, 2026, Amazon Web Services will end support for Amazon Web Services DMS
        Fleet Advisor;. After May 20, 2026, you will no longer be able to access the Amazon Web Services DMS Fleet
        Advisor; console or Amazon Web Services DMS Fleet Advisor; resources. For more information, see Amazon Web
        Services DMS Fleet Advisor end of support. Returns a list of the Fleet Advisor collectors in your account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeFleetAdvisorCollectors"),
            headers=[
                param[XAmzTargetDescribeFleetAdvisorCollectorsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_fleet_advisor_collectors_error_mapper,
            request_options=request_options,
        )

    async def describe_fleet_advisor_databases(
        self,
        x_amz_target: XAmzTargetDescribeFleetAdvisorDatabasesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeFleetAdvisorDatabasesErrorBody]:
        """End of support notice: On May 20, 2026, Amazon Web Services will end support for Amazon Web Services DMS
        Fleet Advisor;. After May 20, 2026, you will no longer be able to access the Amazon Web Services DMS Fleet
        Advisor; console or Amazon Web Services DMS Fleet Advisor; resources. For more information, see Amazon Web
        Services DMS Fleet Advisor end of support. Returns a list of Fleet Advisor databases in your account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeFleetAdvisorDatabases"),
            headers=[
                param[XAmzTargetDescribeFleetAdvisorDatabasesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_fleet_advisor_databases_error_mapper,
            request_options=request_options,
        )

    async def describe_fleet_advisor_lsa_analysis(
        self,
        x_amz_target: XAmzTargetDescribeFleetAdvisorLsaAnalysisOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeFleetAdvisorLsaAnalysisErrorBody]:
        """End of support notice: On May 20, 2026, Amazon Web Services will end support for Amazon Web Services DMS
        Fleet Advisor;. After May 20, 2026, you will no longer be able to access the Amazon Web Services DMS Fleet
        Advisor; console or Amazon Web Services DMS Fleet Advisor; resources. For more information, see Amazon Web
        Services DMS Fleet Advisor end of support. Provides descriptions of large-scale assessment (LSA) analyses
        produced by your Fleet Advisor collectors.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeFleetAdvisorLsaAnalysis"),
            headers=[
                param[XAmzTargetDescribeFleetAdvisorLsaAnalysisOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_fleet_advisor_lsa_analysis_error_mapper,
            request_options=request_options,
        )

    async def describe_fleet_advisor_schema_object_summary(
        self,
        x_amz_target: XAmzTargetDescribeFleetAdvisorSchemaObjectSummaryOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeFleetAdvisorSchemaObjectSummaryErrorBody]:
        """End of support notice: On May 20, 2026, Amazon Web Services will end support for Amazon Web Services DMS
        Fleet Advisor;. After May 20, 2026, you will no longer be able to access the Amazon Web Services DMS Fleet
        Advisor; console or Amazon Web Services DMS Fleet Advisor; resources. For more information, see Amazon Web
        Services DMS Fleet Advisor end of support. Provides descriptions of the schemas discovered by your Fleet Advisor
        collectors.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeFleetAdvisorSchemaObjectSummary"),
            headers=[
                param[XAmzTargetDescribeFleetAdvisorSchemaObjectSummaryOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_fleet_advisor_schema_object_summary_error_mapper,
            request_options=request_options,
        )

    async def describe_fleet_advisor_schemas(
        self,
        x_amz_target: XAmzTargetDescribeFleetAdvisorSchemasOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeFleetAdvisorSchemasErrorBody]:
        """End of support notice: On May 20, 2026, Amazon Web Services will end support for Amazon Web Services DMS
        Fleet Advisor;. After May 20, 2026, you will no longer be able to access the Amazon Web Services DMS Fleet
        Advisor; console or Amazon Web Services DMS Fleet Advisor; resources. For more information, see Amazon Web
        Services DMS Fleet Advisor end of support. Returns a list of schemas detected by Fleet Advisor Collectors in
        your account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeFleetAdvisorSchemas"),
            headers=[
                param[XAmzTargetDescribeFleetAdvisorSchemasOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_fleet_advisor_schemas_error_mapper,
            request_options=request_options,
        )

    async def describe_orderable_replication_instances(
        self,
        x_amz_target: XAmzTargetDescribeOrderableReplicationInstancesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Returns information about the replication instance types that can be created in the specified region.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeOrderableReplicationInstances"),
            headers=[
                param[XAmzTargetDescribeOrderableReplicationInstancesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def describe_pending_maintenance_actions(
        self,
        x_amz_target: XAmzTargetDescribePendingMaintenanceActionsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribePendingMaintenanceActionsErrorBody]:
        """Returns a list of upcoming maintenance events for replication instances in your account in the current
        Region.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribePendingMaintenanceActions"),
            headers=[
                param[XAmzTargetDescribePendingMaintenanceActionsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_pending_maintenance_actions_error_mapper,
            request_options=request_options,
        )

    async def describe_recommendation_limitations(
        self,
        x_amz_target: XAmzTargetDescribeRecommendationLimitationsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeRecommendationLimitationsErrorBody]:
        """End of support notice: On May 20, 2026, Amazon Web Services will end support for Amazon Web Services DMS
        Fleet Advisor;. After May 20, 2026, you will no longer be able to access the Amazon Web Services DMS Fleet
        Advisor; console or Amazon Web Services DMS Fleet Advisor; resources. For more information, see Amazon Web
        Services DMS Fleet Advisor end of support. Returns a paginated list of limitations for recommendations of target
        Amazon Web Services engines.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeRecommendationLimitations"),
            headers=[
                param[XAmzTargetDescribeRecommendationLimitationsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_recommendation_limitations_error_mapper,
            request_options=request_options,
        )

    async def describe_recommendations(
        self,
        x_amz_target: XAmzTargetDescribeRecommendationsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeRecommendationsErrorBody]:
        """End of support notice: On May 20, 2026, Amazon Web Services will end support for Amazon Web Services DMS
        Fleet Advisor;. After May 20, 2026, you will no longer be able to access the Amazon Web Services DMS Fleet
        Advisor; console or Amazon Web Services DMS Fleet Advisor; resources. For more information, see Amazon Web
        Services DMS Fleet Advisor end of support. Returns a paginated list of target engine recommendations for your
        source databases.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeRecommendations"),
            headers=[
                param[XAmzTargetDescribeRecommendationsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_recommendations_error_mapper,
            request_options=request_options,
        )

    async def describe_refresh_schemas_status(
        self,
        x_amz_target: XAmzTargetDescribeRefreshSchemasStatusOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeRefreshSchemasStatusErrorBody]:
        """Returns the status of the RefreshSchemas operation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeRefreshSchemasStatus"),
            headers=[
                param[XAmzTargetDescribeRefreshSchemasStatusOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_refresh_schemas_status_error_mapper,
            request_options=request_options,
        )

    async def describe_replication_instance_task_logs(
        self,
        x_amz_target: XAmzTargetDescribeReplicationInstanceTaskLogsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeReplicationInstanceTaskLogsErrorBody]:
        """Returns information about the task logs for the specified task.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeReplicationInstanceTaskLogs"),
            headers=[
                param[XAmzTargetDescribeReplicationInstanceTaskLogsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_replication_instance_task_logs_error_mapper,
            request_options=request_options,
        )

    async def describe_replication_instances(
        self,
        x_amz_target: XAmzTargetDescribeReplicationInstancesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeReplicationInstancesErrorBody]:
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
            error_mapper=describe_replication_instances_error_mapper,
            request_options=request_options,
        )

    async def describe_replication_subnet_groups(
        self,
        x_amz_target: XAmzTargetDescribeReplicationSubnetGroupsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeReplicationSubnetGroupsErrorBody]:
        """Returns information about the replication subnet groups.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeReplicationSubnetGroups"),
            headers=[
                param[XAmzTargetDescribeReplicationSubnetGroupsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_replication_subnet_groups_error_mapper,
            request_options=request_options,
        )

    async def describe_replication_task_assessment_results(
        self,
        x_amz_target: XAmzTargetDescribeReplicationTaskAssessmentResultsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeReplicationTaskAssessmentResultsErrorBody]:
        """Returns the task assessment results from the Amazon S3 bucket that DMS creates in your Amazon Web Services
        account. This action always returns the latest results. For more information about DMS task assessments, see
        Creating a task assessment report in the Database Migration Service User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeReplicationTaskAssessmentResults"),
            headers=[
                param[XAmzTargetDescribeReplicationTaskAssessmentResultsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_replication_task_assessment_results_error_mapper,
            request_options=request_options,
        )

    async def describe_replication_task_assessment_runs(
        self,
        x_amz_target: XAmzTargetDescribeReplicationTaskAssessmentRunsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeReplicationTaskAssessmentRunsErrorBody]:
        """Returns a paginated list of premigration assessment runs based on filter settings. These filter settings can
        specify a combination of premigration assessment runs, migration tasks, replication instances, and assessment
        run status values. This operation doesn't return information about individual assessments. For this information,
        see the DescribeReplicationTaskIndividualAssessments operation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeReplicationTaskAssessmentRuns"),
            headers=[
                param[XAmzTargetDescribeReplicationTaskAssessmentRunsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_replication_task_assessment_runs_error_mapper,
            request_options=request_options,
        )

    async def describe_replication_task_individual_assessments(
        self,
        x_amz_target: XAmzTargetDescribeReplicationTaskIndividualAssessmentsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeReplicationTaskIndividualAssessmentsErrorBody]:
        """Returns a paginated list of individual assessments based on filter settings. These filter settings can
        specify a combination of premigration assessment runs, migration tasks, and assessment status values.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeReplicationTaskIndividualAssessments"),
            headers=[
                param[XAmzTargetDescribeReplicationTaskIndividualAssessmentsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_replication_task_individual_assessments_error_mapper,
            request_options=request_options,
        )

    async def describe_replication_tasks(
        self,
        x_amz_target: XAmzTargetDescribeReplicationTasksOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeReplicationTasksErrorBody]:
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
            error_mapper=describe_replication_tasks_error_mapper,
            request_options=request_options,
        )

    async def describe_schemas(
        self, x_amz_target: XAmzTargetDescribeSchemasOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeSchemasErrorBody]:
        """Returns information about the schema for the specified endpoint.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeSchemas"),
            headers=[
                param[XAmzTargetDescribeSchemasOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_schemas_error_mapper,
            request_options=request_options,
        )

    async def describe_table_statistics(
        self,
        x_amz_target: XAmzTargetDescribeTableStatisticsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeTableStatisticsErrorBody]:
        """Returns table statistics on the database migration task, including table name, rows inserted, rows updated,
        and rows deleted. Note that the "last updated" column the DMS console only indicates the time that DMS last
        updated the table statistics record for a table. It does not indicate the time of the last update to the table.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeTableStatistics"),
            headers=[
                param[XAmzTargetDescribeTableStatisticsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_table_statistics_error_mapper,
            request_options=request_options,
        )

    async def import_certificate(
        self,
        x_amz_target: XAmzTargetImportCertificateOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ImportCertificateErrorBody]:
        """Uploads the specified certificate.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ImportCertificate"),
            headers=[
                param[XAmzTargetImportCertificateOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=import_certificate_error_mapper,
            request_options=request_options,
        )

    async def list_tags_for_resource(
        self,
        x_amz_target: XAmzTargetListTagsForResourceOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListTagsForResourceErrorBody]:
        """Lists all metadata tags attached to an DMS resource, including replication instance, endpoint, subnet group,
        and migration task. For more information, see Tag data type description.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListTagsForResource"),
            headers=[
                param[XAmzTargetListTagsForResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_tags_for_resource_error_mapper,
            request_options=request_options,
        )

    async def modify_endpoint(
        self, x_amz_target: XAmzTargetModifyEndpointOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ModifyEndpointErrorBody]:
        """Modifies the specified endpoint. For a MySQL source or target endpoint, don't explicitly specify the database
        using the DatabaseName request parameter on the ModifyEndpoint API call. Specifying DatabaseName when you modify
        a MySQL endpoint replicates all the task tables to this single database. For MySQL endpoints, you specify the
        database only when you specify the schema in the table-mapping rules of the DMS task.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ModifyEndpoint"),
            headers=[
                param[XAmzTargetModifyEndpointOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=modify_endpoint_error_mapper,
            request_options=request_options,
        )

    async def modify_event_subscription(
        self,
        x_amz_target: XAmzTargetModifyEventSubscriptionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ModifyEventSubscriptionErrorBody]:
        """Modifies an existing DMS event notification subscription.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ModifyEventSubscription"),
            headers=[
                param[XAmzTargetModifyEventSubscriptionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=modify_event_subscription_error_mapper,
            request_options=request_options,
        )

    async def modify_replication_instance(
        self,
        x_amz_target: XAmzTargetModifyReplicationInstanceOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ModifyReplicationInstanceErrorBody]:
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
            error_mapper=modify_replication_instance_error_mapper,
            request_options=request_options,
        )

    async def modify_replication_subnet_group(
        self,
        x_amz_target: XAmzTargetModifyReplicationSubnetGroupOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ModifyReplicationSubnetGroupErrorBody]:
        """Modifies the settings for the specified replication subnet group.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ModifyReplicationSubnetGroup"),
            headers=[
                param[XAmzTargetModifyReplicationSubnetGroupOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=modify_replication_subnet_group_error_mapper,
            request_options=request_options,
        )

    async def modify_replication_task(
        self,
        x_amz_target: XAmzTargetModifyReplicationTaskOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ModifyReplicationTaskErrorBody]:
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
            error_mapper=modify_replication_task_error_mapper,
            request_options=request_options,
        )

    async def move_replication_task(
        self,
        x_amz_target: XAmzTargetMoveReplicationTaskOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, MoveReplicationTaskErrorBody]:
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
            error_mapper=move_replication_task_error_mapper,
            request_options=request_options,
        )

    async def reboot_replication_instance(
        self,
        x_amz_target: XAmzTargetRebootReplicationInstanceOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RebootReplicationInstanceErrorBody]:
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
            error_mapper=reboot_replication_instance_error_mapper,
            request_options=request_options,
        )

    async def refresh_schemas(
        self, x_amz_target: XAmzTargetRefreshSchemasOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, RefreshSchemasErrorBody]:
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
            error_mapper=refresh_schemas_error_mapper,
            request_options=request_options,
        )

    async def reload_tables(
        self, x_amz_target: XAmzTargetReloadTablesOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ReloadTablesErrorBody]:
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
            error_mapper=reload_tables_error_mapper,
            request_options=request_options,
        )

    async def remove_tags_from_resource(
        self,
        x_amz_target: XAmzTargetRemoveTagsFromResourceOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RemoveTagsFromResourceErrorBody]:
        """Removes metadata tags from an DMS resource, including replication instance, endpoint, subnet group, and
        migration task. For more information, see Tag data type description.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#RemoveTagsFromResource"),
            headers=[
                param[XAmzTargetRemoveTagsFromResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=remove_tags_from_resource_error_mapper,
            request_options=request_options,
        )

    async def run_fleet_advisor_lsa_analysis(
        self,
        x_amz_target: XAmzTargetRunFleetAdvisorLsaAnalysisOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RunFleetAdvisorLsaAnalysisErrorBody]:
        """End of support notice: On May 20, 2026, Amazon Web Services will end support for Amazon Web Services DMS
        Fleet Advisor;. After May 20, 2026, you will no longer be able to access the Amazon Web Services DMS Fleet
        Advisor; console or Amazon Web Services DMS Fleet Advisor; resources. For more information, see Amazon Web
        Services DMS Fleet Advisor end of support. Runs large-scale assessment (LSA) analysis on every Fleet Advisor
        collector in your account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#RunFleetAdvisorLsaAnalysis"),
            headers=[
                param[XAmzTargetRunFleetAdvisorLsaAnalysisOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=run_fleet_advisor_lsa_analysis_error_mapper,
            request_options=request_options,
        )

    async def start_recommendations(
        self,
        x_amz_target: XAmzTargetStartRecommendationsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, StartRecommendationsErrorBody]:
        """End of support notice: On May 20, 2026, Amazon Web Services will end support for Amazon Web Services DMS
        Fleet Advisor;. After May 20, 2026, you will no longer be able to access the Amazon Web Services DMS Fleet
        Advisor; console or Amazon Web Services DMS Fleet Advisor; resources. For more information, see Amazon Web
        Services DMS Fleet Advisor end of support. Starts the analysis of your source database to provide
        recommendations of target engines. You can create recommendations for multiple source databases using
        BatchStartRecommendations.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#StartRecommendations"),
            headers=[
                param[XAmzTargetStartRecommendationsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=start_recommendations_error_mapper,
            request_options=request_options,
        )

    async def start_replication_task(
        self,
        x_amz_target: XAmzTargetStartReplicationTaskOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, StartReplicationTaskErrorBody]:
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
            error_mapper=start_replication_task_error_mapper,
            request_options=request_options,
        )

    async def start_replication_task_assessment(
        self,
        x_amz_target: XAmzTargetStartReplicationTaskAssessmentOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, StartReplicationTaskAssessmentErrorBody]:
        """Starts the replication task assessment for unsupported data types in the source database. You can only use
        this operation for a task if the following conditions are true: The task must be in the stopped state. The task
        must have successful connections to the source and target. If either of these conditions are not met, an
        InvalidResourceStateFault error will result. For information about DMS task assessments, see Creating a task
        assessment report in the Database Migration Service User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#StartReplicationTaskAssessment"),
            headers=[
                param[XAmzTargetStartReplicationTaskAssessmentOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=start_replication_task_assessment_error_mapper,
            request_options=request_options,
        )

    async def start_replication_task_assessment_run(
        self,
        x_amz_target: XAmzTargetStartReplicationTaskAssessmentRunOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, StartReplicationTaskAssessmentRunErrorBody]:
        """Starts a new premigration assessment run for one or more individual assessments of a migration task. The
        assessments that you can specify depend on the source and target database engine and the migration type defined
        for the given task. To run this operation, your migration task must already be created. After you run this
        operation, you can review the status of each individual assessment. You can also run the migration task manually
        after the assessment run and its individual assessments complete.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#StartReplicationTaskAssessmentRun"),
            headers=[
                param[XAmzTargetStartReplicationTaskAssessmentRunOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=start_replication_task_assessment_run_error_mapper,
            request_options=request_options,
        )

    async def stop_replication_task(
        self,
        x_amz_target: XAmzTargetStopReplicationTaskOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, StopReplicationTaskErrorBody]:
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
            error_mapper=stop_replication_task_error_mapper,
            request_options=request_options,
        )

    async def test_connection(
        self, x_amz_target: XAmzTargetTestConnectionOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, TestConnectionErrorBody]:
        """Tests the connection between the replication instance and the endpoint.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#TestConnection"),
            headers=[
                param[XAmzTargetTestConnectionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=test_connection_error_mapper,
            request_options=request_options,
        )

    async def update_subscriptions_to_event_bridge(
        self,
        x_amz_target: XAmzTargetUpdateSubscriptionsToEventBridgeOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateSubscriptionsToEventBridgeErrorBody]:
        """Migrates 10 active and enabled Amazon SNS subscriptions at a time and converts them to corresponding Amazon
        EventBridge rules. By default, this operation migrates subscriptions only when all your replication instance
        versions are 3.4.5 or higher. If any replication instances are from versions earlier than 3.4.5, the operation
        raises an error and tells you to upgrade these instances to version 3.4.5 or higher. To enable migration
        regardless of version, set the Force option to true. However, if you don't upgrade instances earlier than
        version 3.4.5, some types of events might not be available when you use Amazon EventBridge. To call this
        operation, make sure that you have certain permissions added to your user account. For more information, see
        Migrating event subscriptions to Amazon EventBridge in the Amazon Web Services Database Migration Service User
        Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateSubscriptionsToEventBridge"),
            headers=[
                param[XAmzTargetUpdateSubscriptionsToEventBridgeOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_subscriptions_to_event_bridge_error_mapper,
            request_options=request_options,
        )
