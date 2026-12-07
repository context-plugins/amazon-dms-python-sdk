from .assessment_report_type import AssessmentReportType, AssessmentReportTypeOrStr
from .auth_mechanism import AuthMechanism, AuthMechanismOrStr
from .auth_mechanism_aws_database_migration_service_data_provider_api import (
    AuthMechanismAwsDatabaseMigrationServiceDataProviderApi,
    AuthMechanismAwsDatabaseMigrationServiceDataProviderApiOrStr,
)
from .auth_type import AuthType, AuthTypeOrStr
from .auth_type_aws_database_migration_service_data_provider_api import (
    AuthTypeAwsDatabaseMigrationServiceDataProviderApi,
    AuthTypeAwsDatabaseMigrationServiceDataProviderApiOrStr,
)
from .auth_type_redis_settings import AuthTypeRedisSettings, AuthTypeRedisSettingsOrStr
from .authentication_method import AuthenticationMethod, AuthenticationMethodOrStr
from .authentication_method_microsoft_sql_server_settings import (
    AuthenticationMethodMicrosoftSqlServerSettings,
    AuthenticationMethodMicrosoftSqlServerSettingsOrStr,
)
from .authentication_method_oracle_settings import (
    AuthenticationMethodOracleSettings,
    AuthenticationMethodOracleSettingsOrStr,
)
from .canned_acl_for_objects import CannedAclForObjects, CannedAclForObjectsOrStr
from .char_length_semantics import CharLengthSemantics, CharLengthSemanticsOrStr
from .collector_status import CollectorStatus, CollectorStatusOrStr
from .compression_type import CompressionType, CompressionTypeOrStr
from .data_format import DataFormat, DataFormatOrStr
from .data_migration_type import DataMigrationType, DataMigrationTypeOrStr
from .data_migration_type_data_migration import DataMigrationTypeDataMigration, DataMigrationTypeDataMigrationOrStr
from .data_migration_type_modify_data_migration_message import (
    DataMigrationTypeModifyDataMigrationMessage,
    DataMigrationTypeModifyDataMigrationMessageOrStr,
)
from .database_mode import DatabaseMode, DatabaseModeOrStr
from .date_partition_delimiter import DatePartitionDelimiter, DatePartitionDelimiterOrStr
from .date_partition_sequence import DatePartitionSequence, DatePartitionSequenceOrStr
from .encoding_type import EncodingType, EncodingTypeOrStr
from .encryption_mode import EncryptionMode, EncryptionModeOrStr
from .encryption_mode_redshift_settings import EncryptionModeRedshiftSettings, EncryptionModeRedshiftSettingsOrStr
from .endpoint_type import EndpointType, EndpointTypeOrStr
from .map_long_varchar_as import MapLongVarcharAs, MapLongVarcharAsOrStr
from .message_format import MessageFormat, MessageFormatOrStr
from .migration_type import MigrationType, MigrationTypeOrStr
from .migration_type_describe_applicable_individual_assessments_message import (
    MigrationTypeDescribeApplicableIndividualAssessmentsMessage,
    MigrationTypeDescribeApplicableIndividualAssessmentsMessageOrStr,
)
from .migration_type_replication_task import MigrationTypeReplicationTask, MigrationTypeReplicationTaskOrStr
from .nesting_level import NestingLevel, NestingLevelOrStr
from .origin import Origin, OriginOrStr
from .origin_start_metadata_model_export_as_script_message import (
    OriginStartMetadataModelExportAsScriptMessage,
    OriginStartMetadataModelExportAsScriptMessageOrStr,
)
from .origin_start_metadata_model_import_message import (
    OriginStartMetadataModelImportMessage,
    OriginStartMetadataModelImportMessageOrStr,
)
from .parquet_version import ParquetVersion, ParquetVersionOrStr
from .plugin_name import PluginName, PluginNameOrStr
from .release_status import ReleaseStatus, ReleaseStatusOrStr
from .release_status_aws_database_migration_service_operations_api import (
    ReleaseStatusAwsDatabaseMigrationServiceOperationsApi,
    ReleaseStatusAwsDatabaseMigrationServiceOperationsApiOrStr,
)
from .reload_option import ReloadOption, ReloadOptionOrStr
from .reload_option_aws_database_migration_service_operations_api import (
    ReloadOptionAwsDatabaseMigrationServiceOperationsApi,
    ReloadOptionAwsDatabaseMigrationServiceOperationsApiOrStr,
)
from .reload_option_reload_tables_message import ReloadOptionReloadTablesMessage, ReloadOptionReloadTablesMessageOrStr
from .replication_type import ReplicationType, ReplicationTypeOrStr
from .replication_type_aws_database_migration_service_replication_config_api import (
    ReplicationTypeAwsDatabaseMigrationServiceReplicationConfigApi,
    ReplicationTypeAwsDatabaseMigrationServiceReplicationConfigApiOrStr,
)
from .replication_type_modify_replication_config_message import (
    ReplicationTypeModifyReplicationConfigMessage,
    ReplicationTypeModifyReplicationConfigMessageOrStr,
)
from .replication_type_replication_config import ReplicationTypeReplicationConfig, ReplicationTypeReplicationConfigOrStr
from .safeguard_policy import SafeguardPolicy, SafeguardPolicyOrStr
from .sasl_mechanism import SaslMechanism, SaslMechanismOrStr
from .security_protocol import SecurityProtocol, SecurityProtocolOrStr
from .source_type import SourceType, SourceTypeOrStr
from .source_type_event import SourceTypeEvent, SourceTypeEventOrStr
from .ssl_endpoint_identification_algorithm import (
    SslEndpointIdentificationAlgorithm,
    SslEndpointIdentificationAlgorithmOrStr,
)
from .ssl_mode import SslMode, SslModeOrStr
from .ssl_mode_aws_database_migration_service_data_provider_api import (
    SslModeAwsDatabaseMigrationServiceDataProviderApi,
    SslModeAwsDatabaseMigrationServiceDataProviderApiOrStr,
)
from .ssl_mode_doc_db_data_provider_settings import (
    SslModeDocDbDataProviderSettings,
    SslModeDocDbDataProviderSettingsOrStr,
)
from .ssl_mode_ibm_db2_luw_data_provider_settings import (
    SslModeIbmDb2LuwDataProviderSettings,
    SslModeIbmDb2LuwDataProviderSettingsOrStr,
)
from .ssl_mode_ibm_db2_zos_data_provider_settings import (
    SslModeIbmDb2ZOsDataProviderSettings,
    SslModeIbmDb2ZOsDataProviderSettingsOrStr,
)
from .ssl_mode_maria_db_data_provider_settings import (
    SslModeMariaDbDataProviderSettings,
    SslModeMariaDbDataProviderSettingsOrStr,
)
from .ssl_mode_microsoft_sql_server_data_provider_settings import (
    SslModeMicrosoftSqlServerDataProviderSettings,
    SslModeMicrosoftSqlServerDataProviderSettingsOrStr,
)
from .ssl_mode_mongo_db_data_provider_settings import (
    SslModeMongoDbDataProviderSettings,
    SslModeMongoDbDataProviderSettingsOrStr,
)
from .ssl_mode_my_sql_data_provider_settings import (
    SslModeMySqlDataProviderSettings,
    SslModeMySqlDataProviderSettingsOrStr,
)
from .ssl_mode_oracle_data_provider_settings import (
    SslModeOracleDataProviderSettings,
    SslModeOracleDataProviderSettingsOrStr,
)
from .ssl_mode_sybase_ase_data_provider_settings import (
    SslModeSybaseAseDataProviderSettings,
    SslModeSybaseAseDataProviderSettingsOrStr,
)
from .ssl_mode_variant_jbqikv import SslModeVariantJbqikv, SslModeVariantJbqikvOrStr
from .ssl_security_protocol import SslSecurityProtocol, SslSecurityProtocolOrStr
from .start_replication_task_type import StartReplicationTaskType, StartReplicationTaskTypeOrStr
from .start_type import StartType, StartTypeOrStr
from .status import Status, StatusOrStr
from .table_preparation_mode import TablePreparationMode, TablePreparationModeOrStr
from .target_db_type import TargetDbType, TargetDbTypeOrStr
from .target_db_type_gcp_my_sql_settings import TargetDbTypeGcpMySqlSettings, TargetDbTypeGcpMySqlSettingsOrStr
from .tlog_access_mode import TlogAccessMode, TlogAccessModeOrStr
from .type import Type, TypeOrStr
from .version_status import VersionStatus, VersionStatusOrStr
from .x_amz_target import XAmzTarget, XAmzTargetOrStr
from .x_amz_target_apply_pending_maintenance_action import (
    XAmzTargetApplyPendingMaintenanceAction,
    XAmzTargetApplyPendingMaintenanceActionOrStr,
)
from .x_amz_target_aws_database_migration_service_data_migration_api import (
    XAmzTargetAwsDatabaseMigrationServiceDataMigrationApi,
    XAmzTargetAwsDatabaseMigrationServiceDataMigrationApiOrStr,
)
from .x_amz_target_aws_database_migration_service_data_provider_api import (
    XAmzTargetAwsDatabaseMigrationServiceDataProviderApi,
    XAmzTargetAwsDatabaseMigrationServiceDataProviderApiOrStr,
)
from .x_amz_target_aws_database_migration_service_instance_profile_api import (
    XAmzTargetAwsDatabaseMigrationServiceInstanceProfileApi,
    XAmzTargetAwsDatabaseMigrationServiceInstanceProfileApiOrStr,
)
from .x_amz_target_aws_database_migration_service_metadata_model_assessment_api import (
    XAmzTargetAwsDatabaseMigrationServiceMetadataModelAssessmentApi,
    XAmzTargetAwsDatabaseMigrationServiceMetadataModelAssessmentApiOrStr,
)
from .x_amz_target_aws_database_migration_service_metadata_model_conversion_api import (
    XAmzTargetAwsDatabaseMigrationServiceMetadataModelConversionApi,
    XAmzTargetAwsDatabaseMigrationServiceMetadataModelConversionApiOrStr,
)
from .x_amz_target_aws_database_migration_service_metadata_model_creation_api import (
    XAmzTargetAwsDatabaseMigrationServiceMetadataModelCreationApi,
    XAmzTargetAwsDatabaseMigrationServiceMetadataModelCreationApiOrStr,
)
from .x_amz_target_aws_database_migration_service_migration_project_api import (
    XAmzTargetAwsDatabaseMigrationServiceMigrationProjectApi,
    XAmzTargetAwsDatabaseMigrationServiceMigrationProjectApiOrStr,
)
from .x_amz_target_aws_database_migration_service_replication_api import (
    XAmzTargetAwsDatabaseMigrationServiceReplicationApi,
    XAmzTargetAwsDatabaseMigrationServiceReplicationApiOrStr,
)
from .x_amz_target_aws_database_migration_service_replication_config_api import (
    XAmzTargetAwsDatabaseMigrationServiceReplicationConfigApi,
    XAmzTargetAwsDatabaseMigrationServiceReplicationConfigApiOrStr,
)
from .x_amz_target_batch_start_recommendations import (
    XAmzTargetBatchStartRecommendations,
    XAmzTargetBatchStartRecommendationsOrStr,
)
from .x_amz_target_cancel_replication_task_assessment_run import (
    XAmzTargetCancelReplicationTaskAssessmentRun,
    XAmzTargetCancelReplicationTaskAssessmentRunOrStr,
)
from .x_amz_target_create_endpoint import XAmzTargetCreateEndpoint, XAmzTargetCreateEndpointOrStr
from .x_amz_target_create_event_subscription import (
    XAmzTargetCreateEventSubscription,
    XAmzTargetCreateEventSubscriptionOrStr,
)
from .x_amz_target_create_fleet_advisor_collector import (
    XAmzTargetCreateFleetAdvisorCollector,
    XAmzTargetCreateFleetAdvisorCollectorOrStr,
)
from .x_amz_target_create_replication_instance import (
    XAmzTargetCreateReplicationInstance,
    XAmzTargetCreateReplicationInstanceOrStr,
)
from .x_amz_target_create_replication_subnet_group import (
    XAmzTargetCreateReplicationSubnetGroup,
    XAmzTargetCreateReplicationSubnetGroupOrStr,
)
from .x_amz_target_create_replication_task import XAmzTargetCreateReplicationTask, XAmzTargetCreateReplicationTaskOrStr
from .x_amz_target_delete_certificate import XAmzTargetDeleteCertificate, XAmzTargetDeleteCertificateOrStr
from .x_amz_target_delete_connection import XAmzTargetDeleteConnection, XAmzTargetDeleteConnectionOrStr
from .x_amz_target_delete_data_migration import XAmzTargetDeleteDataMigration, XAmzTargetDeleteDataMigrationOrStr
from .x_amz_target_delete_data_provider import XAmzTargetDeleteDataProvider, XAmzTargetDeleteDataProviderOrStr
from .x_amz_target_delete_endpoint import XAmzTargetDeleteEndpoint, XAmzTargetDeleteEndpointOrStr
from .x_amz_target_delete_event_subscription import (
    XAmzTargetDeleteEventSubscription,
    XAmzTargetDeleteEventSubscriptionOrStr,
)
from .x_amz_target_delete_fleet_advisor_collector import (
    XAmzTargetDeleteFleetAdvisorCollector,
    XAmzTargetDeleteFleetAdvisorCollectorOrStr,
)
from .x_amz_target_delete_fleet_advisor_databases import (
    XAmzTargetDeleteFleetAdvisorDatabases,
    XAmzTargetDeleteFleetAdvisorDatabasesOrStr,
)
from .x_amz_target_delete_instance_profile import XAmzTargetDeleteInstanceProfile, XAmzTargetDeleteInstanceProfileOrStr
from .x_amz_target_delete_migration_project import (
    XAmzTargetDeleteMigrationProject,
    XAmzTargetDeleteMigrationProjectOrStr,
)
from .x_amz_target_delete_replication_config import (
    XAmzTargetDeleteReplicationConfig,
    XAmzTargetDeleteReplicationConfigOrStr,
)
from .x_amz_target_delete_replication_instance import (
    XAmzTargetDeleteReplicationInstance,
    XAmzTargetDeleteReplicationInstanceOrStr,
)
from .x_amz_target_delete_replication_subnet_group import (
    XAmzTargetDeleteReplicationSubnetGroup,
    XAmzTargetDeleteReplicationSubnetGroupOrStr,
)
from .x_amz_target_delete_replication_task import XAmzTargetDeleteReplicationTask, XAmzTargetDeleteReplicationTaskOrStr
from .x_amz_target_delete_replication_task_assessment_run import (
    XAmzTargetDeleteReplicationTaskAssessmentRun,
    XAmzTargetDeleteReplicationTaskAssessmentRunOrStr,
)
from .x_amz_target_describe_account_attributes import (
    XAmzTargetDescribeAccountAttributes,
    XAmzTargetDescribeAccountAttributesOrStr,
)
from .x_amz_target_describe_applicable_individual_assessments import (
    XAmzTargetDescribeApplicableIndividualAssessments,
    XAmzTargetDescribeApplicableIndividualAssessmentsOrStr,
)
from .x_amz_target_describe_certificates import XAmzTargetDescribeCertificates, XAmzTargetDescribeCertificatesOrStr
from .x_amz_target_describe_connections import XAmzTargetDescribeConnections, XAmzTargetDescribeConnectionsOrStr
from .x_amz_target_describe_conversion_configuration import (
    XAmzTargetDescribeConversionConfiguration,
    XAmzTargetDescribeConversionConfigurationOrStr,
)
from .x_amz_target_describe_data_migrations import (
    XAmzTargetDescribeDataMigrations,
    XAmzTargetDescribeDataMigrationsOrStr,
)
from .x_amz_target_describe_data_providers import XAmzTargetDescribeDataProviders, XAmzTargetDescribeDataProvidersOrStr
from .x_amz_target_describe_endpoint_settings import (
    XAmzTargetDescribeEndpointSettings,
    XAmzTargetDescribeEndpointSettingsOrStr,
)
from .x_amz_target_describe_endpoint_types import XAmzTargetDescribeEndpointTypes, XAmzTargetDescribeEndpointTypesOrStr
from .x_amz_target_describe_endpoints import XAmzTargetDescribeEndpoints, XAmzTargetDescribeEndpointsOrStr
from .x_amz_target_describe_engine_versions import (
    XAmzTargetDescribeEngineVersions,
    XAmzTargetDescribeEngineVersionsOrStr,
)
from .x_amz_target_describe_event_categories import (
    XAmzTargetDescribeEventCategories,
    XAmzTargetDescribeEventCategoriesOrStr,
)
from .x_amz_target_describe_event_subscriptions import (
    XAmzTargetDescribeEventSubscriptions,
    XAmzTargetDescribeEventSubscriptionsOrStr,
)
from .x_amz_target_describe_events import XAmzTargetDescribeEvents, XAmzTargetDescribeEventsOrStr
from .x_amz_target_describe_extension_pack_associations import (
    XAmzTargetDescribeExtensionPackAssociations,
    XAmzTargetDescribeExtensionPackAssociationsOrStr,
)
from .x_amz_target_describe_fleet_advisor_collectors import (
    XAmzTargetDescribeFleetAdvisorCollectors,
    XAmzTargetDescribeFleetAdvisorCollectorsOrStr,
)
from .x_amz_target_describe_fleet_advisor_databases import (
    XAmzTargetDescribeFleetAdvisorDatabases,
    XAmzTargetDescribeFleetAdvisorDatabasesOrStr,
)
from .x_amz_target_describe_fleet_advisor_lsa_analysis import (
    XAmzTargetDescribeFleetAdvisorLsaAnalysis,
    XAmzTargetDescribeFleetAdvisorLsaAnalysisOrStr,
)
from .x_amz_target_describe_fleet_advisor_schema_object_summary import (
    XAmzTargetDescribeFleetAdvisorSchemaObjectSummary,
    XAmzTargetDescribeFleetAdvisorSchemaObjectSummaryOrStr,
)
from .x_amz_target_describe_fleet_advisor_schemas import (
    XAmzTargetDescribeFleetAdvisorSchemas,
    XAmzTargetDescribeFleetAdvisorSchemasOrStr,
)
from .x_amz_target_describe_instance_profiles import (
    XAmzTargetDescribeInstanceProfiles,
    XAmzTargetDescribeInstanceProfilesOrStr,
)
from .x_amz_target_describe_metadata_model import XAmzTargetDescribeMetadataModel, XAmzTargetDescribeMetadataModelOrStr
from .x_amz_target_describe_metadata_model_children import (
    XAmzTargetDescribeMetadataModelChildren,
    XAmzTargetDescribeMetadataModelChildrenOrStr,
)
from .x_amz_target_describe_metadata_model_conversions import (
    XAmzTargetDescribeMetadataModelConversions,
    XAmzTargetDescribeMetadataModelConversionsOrStr,
)
from .x_amz_target_describe_metadata_model_creations import (
    XAmzTargetDescribeMetadataModelCreations,
    XAmzTargetDescribeMetadataModelCreationsOrStr,
)
from .x_amz_target_describe_metadata_model_exports_as_script import (
    XAmzTargetDescribeMetadataModelExportsAsScript,
    XAmzTargetDescribeMetadataModelExportsAsScriptOrStr,
)
from .x_amz_target_describe_metadata_model_exports_to_target import (
    XAmzTargetDescribeMetadataModelExportsToTarget,
    XAmzTargetDescribeMetadataModelExportsToTargetOrStr,
)
from .x_amz_target_describe_metadata_model_imports import (
    XAmzTargetDescribeMetadataModelImports,
    XAmzTargetDescribeMetadataModelImportsOrStr,
)
from .x_amz_target_describe_migration_projects import (
    XAmzTargetDescribeMigrationProjects,
    XAmzTargetDescribeMigrationProjectsOrStr,
)
from .x_amz_target_describe_orderable_replication_instances import (
    XAmzTargetDescribeOrderableReplicationInstances,
    XAmzTargetDescribeOrderableReplicationInstancesOrStr,
)
from .x_amz_target_describe_pending_maintenance_actions import (
    XAmzTargetDescribePendingMaintenanceActions,
    XAmzTargetDescribePendingMaintenanceActionsOrStr,
)
from .x_amz_target_describe_recommendation_limitations import (
    XAmzTargetDescribeRecommendationLimitations,
    XAmzTargetDescribeRecommendationLimitationsOrStr,
)
from .x_amz_target_describe_recommendations import (
    XAmzTargetDescribeRecommendations,
    XAmzTargetDescribeRecommendationsOrStr,
)
from .x_amz_target_describe_refresh_schemas_status import (
    XAmzTargetDescribeRefreshSchemasStatus,
    XAmzTargetDescribeRefreshSchemasStatusOrStr,
)
from .x_amz_target_describe_replication_configs import (
    XAmzTargetDescribeReplicationConfigs,
    XAmzTargetDescribeReplicationConfigsOrStr,
)
from .x_amz_target_describe_replication_instance_task_logs import (
    XAmzTargetDescribeReplicationInstanceTaskLogs,
    XAmzTargetDescribeReplicationInstanceTaskLogsOrStr,
)
from .x_amz_target_describe_replication_instances import (
    XAmzTargetDescribeReplicationInstances,
    XAmzTargetDescribeReplicationInstancesOrStr,
)
from .x_amz_target_describe_replication_subnet_groups import (
    XAmzTargetDescribeReplicationSubnetGroups,
    XAmzTargetDescribeReplicationSubnetGroupsOrStr,
)
from .x_amz_target_describe_replication_table_statistics import (
    XAmzTargetDescribeReplicationTableStatistics,
    XAmzTargetDescribeReplicationTableStatisticsOrStr,
)
from .x_amz_target_describe_replication_task_assessment_results import (
    XAmzTargetDescribeReplicationTaskAssessmentResults,
    XAmzTargetDescribeReplicationTaskAssessmentResultsOrStr,
)
from .x_amz_target_describe_replication_task_assessment_runs import (
    XAmzTargetDescribeReplicationTaskAssessmentRuns,
    XAmzTargetDescribeReplicationTaskAssessmentRunsOrStr,
)
from .x_amz_target_describe_replication_task_individual_assessments import (
    XAmzTargetDescribeReplicationTaskIndividualAssessments,
    XAmzTargetDescribeReplicationTaskIndividualAssessmentsOrStr,
)
from .x_amz_target_describe_replication_tasks import (
    XAmzTargetDescribeReplicationTasks,
    XAmzTargetDescribeReplicationTasksOrStr,
)
from .x_amz_target_describe_schemas import XAmzTargetDescribeSchemas, XAmzTargetDescribeSchemasOrStr
from .x_amz_target_describe_table_statistics import (
    XAmzTargetDescribeTableStatistics,
    XAmzTargetDescribeTableStatisticsOrStr,
)
from .x_amz_target_export_metadata_model_assessment import (
    XAmzTargetExportMetadataModelAssessment,
    XAmzTargetExportMetadataModelAssessmentOrStr,
)
from .x_amz_target_get_target_selection_rules import (
    XAmzTargetGetTargetSelectionRules,
    XAmzTargetGetTargetSelectionRulesOrStr,
)
from .x_amz_target_import_certificate import XAmzTargetImportCertificate, XAmzTargetImportCertificateOrStr
from .x_amz_target_list_tags_for_resource import XAmzTargetListTagsForResource, XAmzTargetListTagsForResourceOrStr
from .x_amz_target_modify_conversion_configuration import (
    XAmzTargetModifyConversionConfiguration,
    XAmzTargetModifyConversionConfigurationOrStr,
)
from .x_amz_target_modify_data_migration import XAmzTargetModifyDataMigration, XAmzTargetModifyDataMigrationOrStr
from .x_amz_target_modify_data_provider import XAmzTargetModifyDataProvider, XAmzTargetModifyDataProviderOrStr
from .x_amz_target_modify_endpoint import XAmzTargetModifyEndpoint, XAmzTargetModifyEndpointOrStr
from .x_amz_target_modify_event_subscription import (
    XAmzTargetModifyEventSubscription,
    XAmzTargetModifyEventSubscriptionOrStr,
)
from .x_amz_target_modify_instance_profile import XAmzTargetModifyInstanceProfile, XAmzTargetModifyInstanceProfileOrStr
from .x_amz_target_modify_migration_project import (
    XAmzTargetModifyMigrationProject,
    XAmzTargetModifyMigrationProjectOrStr,
)
from .x_amz_target_modify_replication_config import (
    XAmzTargetModifyReplicationConfig,
    XAmzTargetModifyReplicationConfigOrStr,
)
from .x_amz_target_modify_replication_instance import (
    XAmzTargetModifyReplicationInstance,
    XAmzTargetModifyReplicationInstanceOrStr,
)
from .x_amz_target_modify_replication_subnet_group import (
    XAmzTargetModifyReplicationSubnetGroup,
    XAmzTargetModifyReplicationSubnetGroupOrStr,
)
from .x_amz_target_modify_replication_task import XAmzTargetModifyReplicationTask, XAmzTargetModifyReplicationTaskOrStr
from .x_amz_target_move_replication_task import XAmzTargetMoveReplicationTask, XAmzTargetMoveReplicationTaskOrStr
from .x_amz_target_reboot_replication_instance import (
    XAmzTargetRebootReplicationInstance,
    XAmzTargetRebootReplicationInstanceOrStr,
)
from .x_amz_target_refresh_schemas import XAmzTargetRefreshSchemas, XAmzTargetRefreshSchemasOrStr
from .x_amz_target_reload_replication_tables import (
    XAmzTargetReloadReplicationTables,
    XAmzTargetReloadReplicationTablesOrStr,
)
from .x_amz_target_reload_tables import XAmzTargetReloadTables, XAmzTargetReloadTablesOrStr
from .x_amz_target_remove_tags_from_resource import (
    XAmzTargetRemoveTagsFromResource,
    XAmzTargetRemoveTagsFromResourceOrStr,
)
from .x_amz_target_run_fleet_advisor_lsa_analysis import (
    XAmzTargetRunFleetAdvisorLsaAnalysis,
    XAmzTargetRunFleetAdvisorLsaAnalysisOrStr,
)
from .x_amz_target_start_data_migration import XAmzTargetStartDataMigration, XAmzTargetStartDataMigrationOrStr
from .x_amz_target_start_extension_pack_association import (
    XAmzTargetStartExtensionPackAssociation,
    XAmzTargetStartExtensionPackAssociationOrStr,
)
from .x_amz_target_start_metadata_model_assessment import (
    XAmzTargetStartMetadataModelAssessment,
    XAmzTargetStartMetadataModelAssessmentOrStr,
)
from .x_amz_target_start_metadata_model_conversion import (
    XAmzTargetStartMetadataModelConversion,
    XAmzTargetStartMetadataModelConversionOrStr,
)
from .x_amz_target_start_metadata_model_creation import (
    XAmzTargetStartMetadataModelCreation,
    XAmzTargetStartMetadataModelCreationOrStr,
)
from .x_amz_target_start_metadata_model_export_as_script import (
    XAmzTargetStartMetadataModelExportAsScript,
    XAmzTargetStartMetadataModelExportAsScriptOrStr,
)
from .x_amz_target_start_metadata_model_export_to_target import (
    XAmzTargetStartMetadataModelExportToTarget,
    XAmzTargetStartMetadataModelExportToTargetOrStr,
)
from .x_amz_target_start_metadata_model_import import (
    XAmzTargetStartMetadataModelImport,
    XAmzTargetStartMetadataModelImportOrStr,
)
from .x_amz_target_start_recommendations import XAmzTargetStartRecommendations, XAmzTargetStartRecommendationsOrStr
from .x_amz_target_start_replication import XAmzTargetStartReplication, XAmzTargetStartReplicationOrStr
from .x_amz_target_start_replication_task import XAmzTargetStartReplicationTask, XAmzTargetStartReplicationTaskOrStr
from .x_amz_target_start_replication_task_assessment import (
    XAmzTargetStartReplicationTaskAssessment,
    XAmzTargetStartReplicationTaskAssessmentOrStr,
)
from .x_amz_target_start_replication_task_assessment_run import (
    XAmzTargetStartReplicationTaskAssessmentRun,
    XAmzTargetStartReplicationTaskAssessmentRunOrStr,
)
from .x_amz_target_stop_data_migration import XAmzTargetStopDataMigration, XAmzTargetStopDataMigrationOrStr
from .x_amz_target_stop_replication import XAmzTargetStopReplication, XAmzTargetStopReplicationOrStr
from .x_amz_target_stop_replication_task import XAmzTargetStopReplicationTask, XAmzTargetStopReplicationTaskOrStr
from .x_amz_target_test_connection import XAmzTargetTestConnection, XAmzTargetTestConnectionOrStr
from .x_amz_target_update_subscriptions_to_event_bridge import (
    XAmzTargetUpdateSubscriptionsToEventBridge,
    XAmzTargetUpdateSubscriptionsToEventBridgeOrStr,
)

__all__ = [
    "AssessmentReportType",
    "AssessmentReportTypeOrStr",
    "AuthMechanism",
    "AuthMechanismAwsDatabaseMigrationServiceDataProviderApi",
    "AuthMechanismAwsDatabaseMigrationServiceDataProviderApiOrStr",
    "AuthMechanismOrStr",
    "AuthType",
    "AuthTypeAwsDatabaseMigrationServiceDataProviderApi",
    "AuthTypeAwsDatabaseMigrationServiceDataProviderApiOrStr",
    "AuthTypeOrStr",
    "AuthTypeRedisSettings",
    "AuthTypeRedisSettingsOrStr",
    "AuthenticationMethod",
    "AuthenticationMethodMicrosoftSqlServerSettings",
    "AuthenticationMethodMicrosoftSqlServerSettingsOrStr",
    "AuthenticationMethodOrStr",
    "AuthenticationMethodOracleSettings",
    "AuthenticationMethodOracleSettingsOrStr",
    "CannedAclForObjects",
    "CannedAclForObjectsOrStr",
    "CharLengthSemantics",
    "CharLengthSemanticsOrStr",
    "CollectorStatus",
    "CollectorStatusOrStr",
    "CompressionType",
    "CompressionTypeOrStr",
    "DataFormat",
    "DataFormatOrStr",
    "DataMigrationType",
    "DataMigrationTypeDataMigration",
    "DataMigrationTypeDataMigrationOrStr",
    "DataMigrationTypeModifyDataMigrationMessage",
    "DataMigrationTypeModifyDataMigrationMessageOrStr",
    "DataMigrationTypeOrStr",
    "DatabaseMode",
    "DatabaseModeOrStr",
    "DatePartitionDelimiter",
    "DatePartitionDelimiterOrStr",
    "DatePartitionSequence",
    "DatePartitionSequenceOrStr",
    "EncodingType",
    "EncodingTypeOrStr",
    "EncryptionMode",
    "EncryptionModeOrStr",
    "EncryptionModeRedshiftSettings",
    "EncryptionModeRedshiftSettingsOrStr",
    "EndpointType",
    "EndpointTypeOrStr",
    "MapLongVarcharAs",
    "MapLongVarcharAsOrStr",
    "MessageFormat",
    "MessageFormatOrStr",
    "MigrationType",
    "MigrationTypeDescribeApplicableIndividualAssessmentsMessage",
    "MigrationTypeDescribeApplicableIndividualAssessmentsMessageOrStr",
    "MigrationTypeOrStr",
    "MigrationTypeReplicationTask",
    "MigrationTypeReplicationTaskOrStr",
    "NestingLevel",
    "NestingLevelOrStr",
    "Origin",
    "OriginOrStr",
    "OriginStartMetadataModelExportAsScriptMessage",
    "OriginStartMetadataModelExportAsScriptMessageOrStr",
    "OriginStartMetadataModelImportMessage",
    "OriginStartMetadataModelImportMessageOrStr",
    "ParquetVersion",
    "ParquetVersionOrStr",
    "PluginName",
    "PluginNameOrStr",
    "ReleaseStatus",
    "ReleaseStatusAwsDatabaseMigrationServiceOperationsApi",
    "ReleaseStatusAwsDatabaseMigrationServiceOperationsApiOrStr",
    "ReleaseStatusOrStr",
    "ReloadOption",
    "ReloadOptionAwsDatabaseMigrationServiceOperationsApi",
    "ReloadOptionAwsDatabaseMigrationServiceOperationsApiOrStr",
    "ReloadOptionOrStr",
    "ReloadOptionReloadTablesMessage",
    "ReloadOptionReloadTablesMessageOrStr",
    "ReplicationType",
    "ReplicationTypeAwsDatabaseMigrationServiceReplicationConfigApi",
    "ReplicationTypeAwsDatabaseMigrationServiceReplicationConfigApiOrStr",
    "ReplicationTypeModifyReplicationConfigMessage",
    "ReplicationTypeModifyReplicationConfigMessageOrStr",
    "ReplicationTypeOrStr",
    "ReplicationTypeReplicationConfig",
    "ReplicationTypeReplicationConfigOrStr",
    "SafeguardPolicy",
    "SafeguardPolicyOrStr",
    "SaslMechanism",
    "SaslMechanismOrStr",
    "SecurityProtocol",
    "SecurityProtocolOrStr",
    "SourceType",
    "SourceTypeEvent",
    "SourceTypeEventOrStr",
    "SourceTypeOrStr",
    "SslEndpointIdentificationAlgorithm",
    "SslEndpointIdentificationAlgorithmOrStr",
    "SslMode",
    "SslModeAwsDatabaseMigrationServiceDataProviderApi",
    "SslModeAwsDatabaseMigrationServiceDataProviderApiOrStr",
    "SslModeDocDbDataProviderSettings",
    "SslModeDocDbDataProviderSettingsOrStr",
    "SslModeIbmDb2LuwDataProviderSettings",
    "SslModeIbmDb2LuwDataProviderSettingsOrStr",
    "SslModeIbmDb2ZOsDataProviderSettings",
    "SslModeIbmDb2ZOsDataProviderSettingsOrStr",
    "SslModeMariaDbDataProviderSettings",
    "SslModeMariaDbDataProviderSettingsOrStr",
    "SslModeMicrosoftSqlServerDataProviderSettings",
    "SslModeMicrosoftSqlServerDataProviderSettingsOrStr",
    "SslModeMongoDbDataProviderSettings",
    "SslModeMongoDbDataProviderSettingsOrStr",
    "SslModeMySqlDataProviderSettings",
    "SslModeMySqlDataProviderSettingsOrStr",
    "SslModeOrStr",
    "SslModeOracleDataProviderSettings",
    "SslModeOracleDataProviderSettingsOrStr",
    "SslModeSybaseAseDataProviderSettings",
    "SslModeSybaseAseDataProviderSettingsOrStr",
    "SslModeVariantJbqikv",
    "SslModeVariantJbqikvOrStr",
    "SslSecurityProtocol",
    "SslSecurityProtocolOrStr",
    "StartReplicationTaskType",
    "StartReplicationTaskTypeOrStr",
    "StartType",
    "StartTypeOrStr",
    "Status",
    "StatusOrStr",
    "TablePreparationMode",
    "TablePreparationModeOrStr",
    "TargetDbType",
    "TargetDbTypeGcpMySqlSettings",
    "TargetDbTypeGcpMySqlSettingsOrStr",
    "TargetDbTypeOrStr",
    "TlogAccessMode",
    "TlogAccessModeOrStr",
    "Type",
    "TypeOrStr",
    "VersionStatus",
    "VersionStatusOrStr",
    "XAmzTarget",
    "XAmzTargetApplyPendingMaintenanceAction",
    "XAmzTargetApplyPendingMaintenanceActionOrStr",
    "XAmzTargetAwsDatabaseMigrationServiceDataMigrationApi",
    "XAmzTargetAwsDatabaseMigrationServiceDataMigrationApiOrStr",
    "XAmzTargetAwsDatabaseMigrationServiceDataProviderApi",
    "XAmzTargetAwsDatabaseMigrationServiceDataProviderApiOrStr",
    "XAmzTargetAwsDatabaseMigrationServiceInstanceProfileApi",
    "XAmzTargetAwsDatabaseMigrationServiceInstanceProfileApiOrStr",
    "XAmzTargetAwsDatabaseMigrationServiceMetadataModelAssessmentApi",
    "XAmzTargetAwsDatabaseMigrationServiceMetadataModelAssessmentApiOrStr",
    "XAmzTargetAwsDatabaseMigrationServiceMetadataModelConversionApi",
    "XAmzTargetAwsDatabaseMigrationServiceMetadataModelConversionApiOrStr",
    "XAmzTargetAwsDatabaseMigrationServiceMetadataModelCreationApi",
    "XAmzTargetAwsDatabaseMigrationServiceMetadataModelCreationApiOrStr",
    "XAmzTargetAwsDatabaseMigrationServiceMigrationProjectApi",
    "XAmzTargetAwsDatabaseMigrationServiceMigrationProjectApiOrStr",
    "XAmzTargetAwsDatabaseMigrationServiceReplicationApi",
    "XAmzTargetAwsDatabaseMigrationServiceReplicationApiOrStr",
    "XAmzTargetAwsDatabaseMigrationServiceReplicationConfigApi",
    "XAmzTargetAwsDatabaseMigrationServiceReplicationConfigApiOrStr",
    "XAmzTargetBatchStartRecommendations",
    "XAmzTargetBatchStartRecommendationsOrStr",
    "XAmzTargetCancelReplicationTaskAssessmentRun",
    "XAmzTargetCancelReplicationTaskAssessmentRunOrStr",
    "XAmzTargetCreateEndpoint",
    "XAmzTargetCreateEndpointOrStr",
    "XAmzTargetCreateEventSubscription",
    "XAmzTargetCreateEventSubscriptionOrStr",
    "XAmzTargetCreateFleetAdvisorCollector",
    "XAmzTargetCreateFleetAdvisorCollectorOrStr",
    "XAmzTargetCreateReplicationInstance",
    "XAmzTargetCreateReplicationInstanceOrStr",
    "XAmzTargetCreateReplicationSubnetGroup",
    "XAmzTargetCreateReplicationSubnetGroupOrStr",
    "XAmzTargetCreateReplicationTask",
    "XAmzTargetCreateReplicationTaskOrStr",
    "XAmzTargetDeleteCertificate",
    "XAmzTargetDeleteCertificateOrStr",
    "XAmzTargetDeleteConnection",
    "XAmzTargetDeleteConnectionOrStr",
    "XAmzTargetDeleteDataMigration",
    "XAmzTargetDeleteDataMigrationOrStr",
    "XAmzTargetDeleteDataProvider",
    "XAmzTargetDeleteDataProviderOrStr",
    "XAmzTargetDeleteEndpoint",
    "XAmzTargetDeleteEndpointOrStr",
    "XAmzTargetDeleteEventSubscription",
    "XAmzTargetDeleteEventSubscriptionOrStr",
    "XAmzTargetDeleteFleetAdvisorCollector",
    "XAmzTargetDeleteFleetAdvisorCollectorOrStr",
    "XAmzTargetDeleteFleetAdvisorDatabases",
    "XAmzTargetDeleteFleetAdvisorDatabasesOrStr",
    "XAmzTargetDeleteInstanceProfile",
    "XAmzTargetDeleteInstanceProfileOrStr",
    "XAmzTargetDeleteMigrationProject",
    "XAmzTargetDeleteMigrationProjectOrStr",
    "XAmzTargetDeleteReplicationConfig",
    "XAmzTargetDeleteReplicationConfigOrStr",
    "XAmzTargetDeleteReplicationInstance",
    "XAmzTargetDeleteReplicationInstanceOrStr",
    "XAmzTargetDeleteReplicationSubnetGroup",
    "XAmzTargetDeleteReplicationSubnetGroupOrStr",
    "XAmzTargetDeleteReplicationTask",
    "XAmzTargetDeleteReplicationTaskAssessmentRun",
    "XAmzTargetDeleteReplicationTaskAssessmentRunOrStr",
    "XAmzTargetDeleteReplicationTaskOrStr",
    "XAmzTargetDescribeAccountAttributes",
    "XAmzTargetDescribeAccountAttributesOrStr",
    "XAmzTargetDescribeApplicableIndividualAssessments",
    "XAmzTargetDescribeApplicableIndividualAssessmentsOrStr",
    "XAmzTargetDescribeCertificates",
    "XAmzTargetDescribeCertificatesOrStr",
    "XAmzTargetDescribeConnections",
    "XAmzTargetDescribeConnectionsOrStr",
    "XAmzTargetDescribeConversionConfiguration",
    "XAmzTargetDescribeConversionConfigurationOrStr",
    "XAmzTargetDescribeDataMigrations",
    "XAmzTargetDescribeDataMigrationsOrStr",
    "XAmzTargetDescribeDataProviders",
    "XAmzTargetDescribeDataProvidersOrStr",
    "XAmzTargetDescribeEndpointSettings",
    "XAmzTargetDescribeEndpointSettingsOrStr",
    "XAmzTargetDescribeEndpointTypes",
    "XAmzTargetDescribeEndpointTypesOrStr",
    "XAmzTargetDescribeEndpoints",
    "XAmzTargetDescribeEndpointsOrStr",
    "XAmzTargetDescribeEngineVersions",
    "XAmzTargetDescribeEngineVersionsOrStr",
    "XAmzTargetDescribeEventCategories",
    "XAmzTargetDescribeEventCategoriesOrStr",
    "XAmzTargetDescribeEventSubscriptions",
    "XAmzTargetDescribeEventSubscriptionsOrStr",
    "XAmzTargetDescribeEvents",
    "XAmzTargetDescribeEventsOrStr",
    "XAmzTargetDescribeExtensionPackAssociations",
    "XAmzTargetDescribeExtensionPackAssociationsOrStr",
    "XAmzTargetDescribeFleetAdvisorCollectors",
    "XAmzTargetDescribeFleetAdvisorCollectorsOrStr",
    "XAmzTargetDescribeFleetAdvisorDatabases",
    "XAmzTargetDescribeFleetAdvisorDatabasesOrStr",
    "XAmzTargetDescribeFleetAdvisorLsaAnalysis",
    "XAmzTargetDescribeFleetAdvisorLsaAnalysisOrStr",
    "XAmzTargetDescribeFleetAdvisorSchemaObjectSummary",
    "XAmzTargetDescribeFleetAdvisorSchemaObjectSummaryOrStr",
    "XAmzTargetDescribeFleetAdvisorSchemas",
    "XAmzTargetDescribeFleetAdvisorSchemasOrStr",
    "XAmzTargetDescribeInstanceProfiles",
    "XAmzTargetDescribeInstanceProfilesOrStr",
    "XAmzTargetDescribeMetadataModel",
    "XAmzTargetDescribeMetadataModelChildren",
    "XAmzTargetDescribeMetadataModelChildrenOrStr",
    "XAmzTargetDescribeMetadataModelConversions",
    "XAmzTargetDescribeMetadataModelConversionsOrStr",
    "XAmzTargetDescribeMetadataModelCreations",
    "XAmzTargetDescribeMetadataModelCreationsOrStr",
    "XAmzTargetDescribeMetadataModelExportsAsScript",
    "XAmzTargetDescribeMetadataModelExportsAsScriptOrStr",
    "XAmzTargetDescribeMetadataModelExportsToTarget",
    "XAmzTargetDescribeMetadataModelExportsToTargetOrStr",
    "XAmzTargetDescribeMetadataModelImports",
    "XAmzTargetDescribeMetadataModelImportsOrStr",
    "XAmzTargetDescribeMetadataModelOrStr",
    "XAmzTargetDescribeMigrationProjects",
    "XAmzTargetDescribeMigrationProjectsOrStr",
    "XAmzTargetDescribeOrderableReplicationInstances",
    "XAmzTargetDescribeOrderableReplicationInstancesOrStr",
    "XAmzTargetDescribePendingMaintenanceActions",
    "XAmzTargetDescribePendingMaintenanceActionsOrStr",
    "XAmzTargetDescribeRecommendationLimitations",
    "XAmzTargetDescribeRecommendationLimitationsOrStr",
    "XAmzTargetDescribeRecommendations",
    "XAmzTargetDescribeRecommendationsOrStr",
    "XAmzTargetDescribeRefreshSchemasStatus",
    "XAmzTargetDescribeRefreshSchemasStatusOrStr",
    "XAmzTargetDescribeReplicationConfigs",
    "XAmzTargetDescribeReplicationConfigsOrStr",
    "XAmzTargetDescribeReplicationInstanceTaskLogs",
    "XAmzTargetDescribeReplicationInstanceTaskLogsOrStr",
    "XAmzTargetDescribeReplicationInstances",
    "XAmzTargetDescribeReplicationInstancesOrStr",
    "XAmzTargetDescribeReplicationSubnetGroups",
    "XAmzTargetDescribeReplicationSubnetGroupsOrStr",
    "XAmzTargetDescribeReplicationTableStatistics",
    "XAmzTargetDescribeReplicationTableStatisticsOrStr",
    "XAmzTargetDescribeReplicationTaskAssessmentResults",
    "XAmzTargetDescribeReplicationTaskAssessmentResultsOrStr",
    "XAmzTargetDescribeReplicationTaskAssessmentRuns",
    "XAmzTargetDescribeReplicationTaskAssessmentRunsOrStr",
    "XAmzTargetDescribeReplicationTaskIndividualAssessments",
    "XAmzTargetDescribeReplicationTaskIndividualAssessmentsOrStr",
    "XAmzTargetDescribeReplicationTasks",
    "XAmzTargetDescribeReplicationTasksOrStr",
    "XAmzTargetDescribeSchemas",
    "XAmzTargetDescribeSchemasOrStr",
    "XAmzTargetDescribeTableStatistics",
    "XAmzTargetDescribeTableStatisticsOrStr",
    "XAmzTargetExportMetadataModelAssessment",
    "XAmzTargetExportMetadataModelAssessmentOrStr",
    "XAmzTargetGetTargetSelectionRules",
    "XAmzTargetGetTargetSelectionRulesOrStr",
    "XAmzTargetImportCertificate",
    "XAmzTargetImportCertificateOrStr",
    "XAmzTargetListTagsForResource",
    "XAmzTargetListTagsForResourceOrStr",
    "XAmzTargetModifyConversionConfiguration",
    "XAmzTargetModifyConversionConfigurationOrStr",
    "XAmzTargetModifyDataMigration",
    "XAmzTargetModifyDataMigrationOrStr",
    "XAmzTargetModifyDataProvider",
    "XAmzTargetModifyDataProviderOrStr",
    "XAmzTargetModifyEndpoint",
    "XAmzTargetModifyEndpointOrStr",
    "XAmzTargetModifyEventSubscription",
    "XAmzTargetModifyEventSubscriptionOrStr",
    "XAmzTargetModifyInstanceProfile",
    "XAmzTargetModifyInstanceProfileOrStr",
    "XAmzTargetModifyMigrationProject",
    "XAmzTargetModifyMigrationProjectOrStr",
    "XAmzTargetModifyReplicationConfig",
    "XAmzTargetModifyReplicationConfigOrStr",
    "XAmzTargetModifyReplicationInstance",
    "XAmzTargetModifyReplicationInstanceOrStr",
    "XAmzTargetModifyReplicationSubnetGroup",
    "XAmzTargetModifyReplicationSubnetGroupOrStr",
    "XAmzTargetModifyReplicationTask",
    "XAmzTargetModifyReplicationTaskOrStr",
    "XAmzTargetMoveReplicationTask",
    "XAmzTargetMoveReplicationTaskOrStr",
    "XAmzTargetOrStr",
    "XAmzTargetRebootReplicationInstance",
    "XAmzTargetRebootReplicationInstanceOrStr",
    "XAmzTargetRefreshSchemas",
    "XAmzTargetRefreshSchemasOrStr",
    "XAmzTargetReloadReplicationTables",
    "XAmzTargetReloadReplicationTablesOrStr",
    "XAmzTargetReloadTables",
    "XAmzTargetReloadTablesOrStr",
    "XAmzTargetRemoveTagsFromResource",
    "XAmzTargetRemoveTagsFromResourceOrStr",
    "XAmzTargetRunFleetAdvisorLsaAnalysis",
    "XAmzTargetRunFleetAdvisorLsaAnalysisOrStr",
    "XAmzTargetStartDataMigration",
    "XAmzTargetStartDataMigrationOrStr",
    "XAmzTargetStartExtensionPackAssociation",
    "XAmzTargetStartExtensionPackAssociationOrStr",
    "XAmzTargetStartMetadataModelAssessment",
    "XAmzTargetStartMetadataModelAssessmentOrStr",
    "XAmzTargetStartMetadataModelConversion",
    "XAmzTargetStartMetadataModelConversionOrStr",
    "XAmzTargetStartMetadataModelCreation",
    "XAmzTargetStartMetadataModelCreationOrStr",
    "XAmzTargetStartMetadataModelExportAsScript",
    "XAmzTargetStartMetadataModelExportAsScriptOrStr",
    "XAmzTargetStartMetadataModelExportToTarget",
    "XAmzTargetStartMetadataModelExportToTargetOrStr",
    "XAmzTargetStartMetadataModelImport",
    "XAmzTargetStartMetadataModelImportOrStr",
    "XAmzTargetStartRecommendations",
    "XAmzTargetStartRecommendationsOrStr",
    "XAmzTargetStartReplication",
    "XAmzTargetStartReplicationOrStr",
    "XAmzTargetStartReplicationTask",
    "XAmzTargetStartReplicationTaskAssessment",
    "XAmzTargetStartReplicationTaskAssessmentOrStr",
    "XAmzTargetStartReplicationTaskAssessmentRun",
    "XAmzTargetStartReplicationTaskAssessmentRunOrStr",
    "XAmzTargetStartReplicationTaskOrStr",
    "XAmzTargetStopDataMigration",
    "XAmzTargetStopDataMigrationOrStr",
    "XAmzTargetStopReplication",
    "XAmzTargetStopReplicationOrStr",
    "XAmzTargetStopReplicationTask",
    "XAmzTargetStopReplicationTaskOrStr",
    "XAmzTargetTestConnection",
    "XAmzTargetTestConnectionOrStr",
    "XAmzTargetUpdateSubscriptionsToEventBridge",
    "XAmzTargetUpdateSubscriptionsToEventBridgeOrStr",
]
