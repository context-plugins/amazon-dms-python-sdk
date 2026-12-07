<!-- Generated file — do not edit; regenerated with the SDK. -->

# AwsDatabaseMigrationService — operations

Accessor: `client.aws_database_migration_service` · Source: `amazon_dms/apis/aws_database_migration_service.py` · 69 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.aws_database_migration_service.add_tags_to_resource

- **Route**: `POST /#AddTagsToResource`
- **Auth**: `sigv4`
- **Signature**: `def add_tags_to_resource(x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AddTagsToResourceErrorBody]`
- **Error**: `AddTagsToResourceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetOrStr` | `amazon_dms/models/enums/x_amz_target.py` |
| `AddTagsToResourceErrorBody` | `amazon_dms/errors/add_tags_to_resource_error.py` |

### client.aws_database_migration_service.apply_pending_maintenance_action

- **Route**: `POST /#ApplyPendingMaintenanceAction`
- **Auth**: `sigv4`
- **Signature**: `def apply_pending_maintenance_action(x_amz_target: XAmzTargetApplyPendingMaintenanceActionOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ApplyPendingMaintenanceActionErrorBody]`
- **Error**: `ApplyPendingMaintenanceActionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetApplyPendingMaintenanceActionOrStr` | `amazon_dms/models/enums/x_amz_target_apply_pending_maintenance_action.py` |
| `ApplyPendingMaintenanceActionErrorBody` | `amazon_dms/errors/apply_pending_maintenance_action_error.py` |

### client.aws_database_migration_service.batch_start_recommendations

- **Route**: `POST /#BatchStartRecommendations`
- **Auth**: `sigv4`
- **Signature**: `def batch_start_recommendations(x_amz_target: XAmzTargetBatchStartRecommendationsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, BatchStartRecommendationsErrorBody]`
- **Error**: `BatchStartRecommendationsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetBatchStartRecommendationsOrStr` | `amazon_dms/models/enums/x_amz_target_batch_start_recommendations.py` |
| `BatchStartRecommendationsErrorBody` | `amazon_dms/errors/batch_start_recommendations_error.py` |

### client.aws_database_migration_service.cancel_replication_task_assessment_run

- **Route**: `POST /#CancelReplicationTaskAssessmentRun`
- **Auth**: `sigv4`
- **Signature**: `def cancel_replication_task_assessment_run(x_amz_target: XAmzTargetCancelReplicationTaskAssessmentRunOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CancelReplicationTaskAssessmentRunErrorBody]`
- **Error**: `CancelReplicationTaskAssessmentRunErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetCancelReplicationTaskAssessmentRunOrStr` | `amazon_dms/models/enums/x_amz_target_cancel_replication_task_assessment_run.py` |
| `CancelReplicationTaskAssessmentRunErrorBody` | `amazon_dms/errors/cancel_replication_task_assessment_run_error.py` |

### client.aws_database_migration_service.create_endpoint

- **Route**: `POST /#CreateEndpoint`
- **Auth**: `sigv4`
- **Signature**: `def create_endpoint(x_amz_target: XAmzTargetCreateEndpointOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateEndpointErrorBody]`
- **Error**: `CreateEndpointErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetCreateEndpointOrStr` | `amazon_dms/models/enums/x_amz_target_create_endpoint.py` |
| `CreateEndpointErrorBody` | `amazon_dms/errors/create_endpoint_error.py` |

### client.aws_database_migration_service.create_event_subscription

- **Route**: `POST /#CreateEventSubscription`
- **Auth**: `sigv4`
- **Signature**: `def create_event_subscription(x_amz_target: XAmzTargetCreateEventSubscriptionOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateEventSubscriptionErrorBody]`
- **Error**: `CreateEventSubscriptionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetCreateEventSubscriptionOrStr` | `amazon_dms/models/enums/x_amz_target_create_event_subscription.py` |
| `CreateEventSubscriptionErrorBody` | `amazon_dms/errors/create_event_subscription_error.py` |

### client.aws_database_migration_service.create_fleet_advisor_collector

- **Route**: `POST /#CreateFleetAdvisorCollector`
- **Auth**: `sigv4`
- **Signature**: `def create_fleet_advisor_collector(x_amz_target: XAmzTargetCreateFleetAdvisorCollectorOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateFleetAdvisorCollectorErrorBody]`
- **Error**: `CreateFleetAdvisorCollectorErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetCreateFleetAdvisorCollectorOrStr` | `amazon_dms/models/enums/x_amz_target_create_fleet_advisor_collector.py` |
| `CreateFleetAdvisorCollectorErrorBody` | `amazon_dms/errors/create_fleet_advisor_collector_error.py` |

### client.aws_database_migration_service.create_replication_instance

- **Route**: `POST /#CreateReplicationInstance`
- **Auth**: `sigv4`
- **Signature**: `def create_replication_instance(x_amz_target: XAmzTargetCreateReplicationInstanceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateReplicationInstanceErrorBody]`
- **Error**: `CreateReplicationInstanceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetCreateReplicationInstanceOrStr` | `amazon_dms/models/enums/x_amz_target_create_replication_instance.py` |
| `CreateReplicationInstanceErrorBody` | `amazon_dms/errors/create_replication_instance_error.py` |

### client.aws_database_migration_service.create_replication_subnet_group

- **Route**: `POST /#CreateReplicationSubnetGroup`
- **Auth**: `sigv4`
- **Signature**: `def create_replication_subnet_group(x_amz_target: XAmzTargetCreateReplicationSubnetGroupOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateReplicationSubnetGroupErrorBody]`
- **Error**: `CreateReplicationSubnetGroupErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetCreateReplicationSubnetGroupOrStr` | `amazon_dms/models/enums/x_amz_target_create_replication_subnet_group.py` |
| `CreateReplicationSubnetGroupErrorBody` | `amazon_dms/errors/create_replication_subnet_group_error.py` |

### client.aws_database_migration_service.create_replication_task

- **Route**: `POST /#CreateReplicationTask`
- **Auth**: `sigv4`
- **Signature**: `def create_replication_task(x_amz_target: XAmzTargetCreateReplicationTaskOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateReplicationTaskErrorBody]`
- **Error**: `CreateReplicationTaskErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetCreateReplicationTaskOrStr` | `amazon_dms/models/enums/x_amz_target_create_replication_task.py` |
| `CreateReplicationTaskErrorBody` | `amazon_dms/errors/create_replication_task_error.py` |

### client.aws_database_migration_service.delete_certificate

- **Route**: `POST /#DeleteCertificate`
- **Auth**: `sigv4`
- **Signature**: `def delete_certificate(x_amz_target: XAmzTargetDeleteCertificateOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteCertificateErrorBody]`
- **Error**: `DeleteCertificateErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteCertificateOrStr` | `amazon_dms/models/enums/x_amz_target_delete_certificate.py` |
| `DeleteCertificateErrorBody` | `amazon_dms/errors/delete_certificate_error.py` |

### client.aws_database_migration_service.delete_connection

- **Route**: `POST /#DeleteConnection`
- **Auth**: `sigv4`
- **Signature**: `def delete_connection(x_amz_target: XAmzTargetDeleteConnectionOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteConnectionErrorBody]`
- **Error**: `DeleteConnectionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteConnectionOrStr` | `amazon_dms/models/enums/x_amz_target_delete_connection.py` |
| `DeleteConnectionErrorBody` | `amazon_dms/errors/delete_connection_error.py` |

### client.aws_database_migration_service.delete_endpoint

- **Route**: `POST /#DeleteEndpoint`
- **Auth**: `sigv4`
- **Signature**: `def delete_endpoint(x_amz_target: XAmzTargetDeleteEndpointOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteEndpointErrorBody]`
- **Error**: `DeleteEndpointErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteEndpointOrStr` | `amazon_dms/models/enums/x_amz_target_delete_endpoint.py` |
| `DeleteEndpointErrorBody` | `amazon_dms/errors/delete_endpoint_error.py` |

### client.aws_database_migration_service.delete_event_subscription

- **Route**: `POST /#DeleteEventSubscription`
- **Auth**: `sigv4`
- **Signature**: `def delete_event_subscription(x_amz_target: XAmzTargetDeleteEventSubscriptionOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteEventSubscriptionErrorBody]`
- **Error**: `DeleteEventSubscriptionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteEventSubscriptionOrStr` | `amazon_dms/models/enums/x_amz_target_delete_event_subscription.py` |
| `DeleteEventSubscriptionErrorBody` | `amazon_dms/errors/delete_event_subscription_error.py` |

### client.aws_database_migration_service.delete_fleet_advisor_collector

- **Route**: `POST /#DeleteFleetAdvisorCollector`
- **Auth**: `sigv4`
- **Signature**: `def delete_fleet_advisor_collector(x_amz_target: XAmzTargetDeleteFleetAdvisorCollectorOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteFleetAdvisorCollectorErrorBody]`
- **Error**: `DeleteFleetAdvisorCollectorErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteFleetAdvisorCollectorOrStr` | `amazon_dms/models/enums/x_amz_target_delete_fleet_advisor_collector.py` |
| `DeleteFleetAdvisorCollectorErrorBody` | `amazon_dms/errors/delete_fleet_advisor_collector_error.py` |

### client.aws_database_migration_service.delete_fleet_advisor_databases

- **Route**: `POST /#DeleteFleetAdvisorDatabases`
- **Auth**: `sigv4`
- **Signature**: `def delete_fleet_advisor_databases(x_amz_target: XAmzTargetDeleteFleetAdvisorDatabasesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteFleetAdvisorDatabasesErrorBody]`
- **Error**: `DeleteFleetAdvisorDatabasesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteFleetAdvisorDatabasesOrStr` | `amazon_dms/models/enums/x_amz_target_delete_fleet_advisor_databases.py` |
| `DeleteFleetAdvisorDatabasesErrorBody` | `amazon_dms/errors/delete_fleet_advisor_databases_error.py` |

### client.aws_database_migration_service.delete_replication_instance

- **Route**: `POST /#DeleteReplicationInstance`
- **Auth**: `sigv4`
- **Signature**: `def delete_replication_instance(x_amz_target: XAmzTargetDeleteReplicationInstanceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteReplicationInstanceErrorBody]`
- **Error**: `DeleteReplicationInstanceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteReplicationInstanceOrStr` | `amazon_dms/models/enums/x_amz_target_delete_replication_instance.py` |
| `DeleteReplicationInstanceErrorBody` | `amazon_dms/errors/delete_replication_instance_error.py` |

### client.aws_database_migration_service.delete_replication_subnet_group

- **Route**: `POST /#DeleteReplicationSubnetGroup`
- **Auth**: `sigv4`
- **Signature**: `def delete_replication_subnet_group(x_amz_target: XAmzTargetDeleteReplicationSubnetGroupOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteReplicationSubnetGroupErrorBody]`
- **Error**: `DeleteReplicationSubnetGroupErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteReplicationSubnetGroupOrStr` | `amazon_dms/models/enums/x_amz_target_delete_replication_subnet_group.py` |
| `DeleteReplicationSubnetGroupErrorBody` | `amazon_dms/errors/delete_replication_subnet_group_error.py` |

### client.aws_database_migration_service.delete_replication_task

- **Route**: `POST /#DeleteReplicationTask`
- **Auth**: `sigv4`
- **Signature**: `def delete_replication_task(x_amz_target: XAmzTargetDeleteReplicationTaskOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteReplicationTaskErrorBody]`
- **Error**: `DeleteReplicationTaskErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteReplicationTaskOrStr` | `amazon_dms/models/enums/x_amz_target_delete_replication_task.py` |
| `DeleteReplicationTaskErrorBody` | `amazon_dms/errors/delete_replication_task_error.py` |

### client.aws_database_migration_service.delete_replication_task_assessment_run

- **Route**: `POST /#DeleteReplicationTaskAssessmentRun`
- **Auth**: `sigv4`
- **Signature**: `def delete_replication_task_assessment_run(x_amz_target: XAmzTargetDeleteReplicationTaskAssessmentRunOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteReplicationTaskAssessmentRunErrorBody]`
- **Error**: `DeleteReplicationTaskAssessmentRunErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteReplicationTaskAssessmentRunOrStr` | `amazon_dms/models/enums/x_amz_target_delete_replication_task_assessment_run.py` |
| `DeleteReplicationTaskAssessmentRunErrorBody` | `amazon_dms/errors/delete_replication_task_assessment_run_error.py` |

### client.aws_database_migration_service.describe_account_attributes

- **Route**: `POST /#DescribeAccountAttributes`
- **Auth**: `sigv4`
- **Signature**: `def describe_account_attributes(x_amz_target: XAmzTargetDescribeAccountAttributesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeAccountAttributesOrStr` | `amazon_dms/models/enums/x_amz_target_describe_account_attributes.py` |

### client.aws_database_migration_service.describe_applicable_individual_assessments

- **Route**: `POST /#DescribeApplicableIndividualAssessments`
- **Auth**: `sigv4`
- **Signature**: `def describe_applicable_individual_assessments(x_amz_target: XAmzTargetDescribeApplicableIndividualAssessmentsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeApplicableIndividualAssessmentsErrorBody]`
- **Error**: `DescribeApplicableIndividualAssessmentsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeApplicableIndividualAssessmentsOrStr` | `amazon_dms/models/enums/x_amz_target_describe_applicable_individual_assessments.py` |
| `DescribeApplicableIndividualAssessmentsErrorBody` | `amazon_dms/errors/describe_applicable_individual_assessments_error.py` |

### client.aws_database_migration_service.describe_certificates

- **Route**: `POST /#DescribeCertificates`
- **Auth**: `sigv4`
- **Signature**: `def describe_certificates(x_amz_target: XAmzTargetDescribeCertificatesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeCertificatesErrorBody]`
- **Error**: `DescribeCertificatesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeCertificatesOrStr` | `amazon_dms/models/enums/x_amz_target_describe_certificates.py` |
| `DescribeCertificatesErrorBody` | `amazon_dms/errors/describe_certificates_error.py` |

### client.aws_database_migration_service.describe_connections

- **Route**: `POST /#DescribeConnections`
- **Auth**: `sigv4`
- **Signature**: `def describe_connections(x_amz_target: XAmzTargetDescribeConnectionsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeConnectionsErrorBody]`
- **Error**: `DescribeConnectionsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeConnectionsOrStr` | `amazon_dms/models/enums/x_amz_target_describe_connections.py` |
| `DescribeConnectionsErrorBody` | `amazon_dms/errors/describe_connections_error.py` |

### client.aws_database_migration_service.describe_endpoint_settings

- **Route**: `POST /#DescribeEndpointSettings`
- **Auth**: `sigv4`
- **Signature**: `def describe_endpoint_settings(x_amz_target: XAmzTargetDescribeEndpointSettingsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeEndpointSettingsOrStr` | `amazon_dms/models/enums/x_amz_target_describe_endpoint_settings.py` |

### client.aws_database_migration_service.describe_endpoint_types

- **Route**: `POST /#DescribeEndpointTypes`
- **Auth**: `sigv4`
- **Signature**: `def describe_endpoint_types(x_amz_target: XAmzTargetDescribeEndpointTypesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeEndpointTypesOrStr` | `amazon_dms/models/enums/x_amz_target_describe_endpoint_types.py` |

### client.aws_database_migration_service.describe_endpoints

- **Route**: `POST /#DescribeEndpoints`
- **Auth**: `sigv4`
- **Signature**: `def describe_endpoints(x_amz_target: XAmzTargetDescribeEndpointsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeEndpointsErrorBody]`
- **Error**: `DescribeEndpointsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeEndpointsOrStr` | `amazon_dms/models/enums/x_amz_target_describe_endpoints.py` |
| `DescribeEndpointsErrorBody` | `amazon_dms/errors/describe_endpoints_error.py` |

### client.aws_database_migration_service.describe_event_categories

- **Route**: `POST /#DescribeEventCategories`
- **Auth**: `sigv4`
- **Signature**: `def describe_event_categories(x_amz_target: XAmzTargetDescribeEventCategoriesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeEventCategoriesOrStr` | `amazon_dms/models/enums/x_amz_target_describe_event_categories.py` |

### client.aws_database_migration_service.describe_event_subscriptions

- **Route**: `POST /#DescribeEventSubscriptions`
- **Auth**: `sigv4`
- **Signature**: `def describe_event_subscriptions(x_amz_target: XAmzTargetDescribeEventSubscriptionsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeEventSubscriptionsErrorBody]`
- **Error**: `DescribeEventSubscriptionsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeEventSubscriptionsOrStr` | `amazon_dms/models/enums/x_amz_target_describe_event_subscriptions.py` |
| `DescribeEventSubscriptionsErrorBody` | `amazon_dms/errors/describe_event_subscriptions_error.py` |

### client.aws_database_migration_service.describe_events

- **Route**: `POST /#DescribeEvents`
- **Auth**: `sigv4`
- **Signature**: `def describe_events(x_amz_target: XAmzTargetDescribeEventsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeEventsOrStr` | `amazon_dms/models/enums/x_amz_target_describe_events.py` |

### client.aws_database_migration_service.describe_fleet_advisor_collectors

- **Route**: `POST /#DescribeFleetAdvisorCollectors`
- **Auth**: `sigv4`
- **Signature**: `def describe_fleet_advisor_collectors(x_amz_target: XAmzTargetDescribeFleetAdvisorCollectorsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeFleetAdvisorCollectorsErrorBody]`
- **Error**: `DescribeFleetAdvisorCollectorsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeFleetAdvisorCollectorsOrStr` | `amazon_dms/models/enums/x_amz_target_describe_fleet_advisor_collectors.py` |
| `DescribeFleetAdvisorCollectorsErrorBody` | `amazon_dms/errors/describe_fleet_advisor_collectors_error.py` |

### client.aws_database_migration_service.describe_fleet_advisor_databases

- **Route**: `POST /#DescribeFleetAdvisorDatabases`
- **Auth**: `sigv4`
- **Signature**: `def describe_fleet_advisor_databases(x_amz_target: XAmzTargetDescribeFleetAdvisorDatabasesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeFleetAdvisorDatabasesErrorBody]`
- **Error**: `DescribeFleetAdvisorDatabasesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeFleetAdvisorDatabasesOrStr` | `amazon_dms/models/enums/x_amz_target_describe_fleet_advisor_databases.py` |
| `DescribeFleetAdvisorDatabasesErrorBody` | `amazon_dms/errors/describe_fleet_advisor_databases_error.py` |

### client.aws_database_migration_service.describe_fleet_advisor_lsa_analysis

- **Route**: `POST /#DescribeFleetAdvisorLsaAnalysis`
- **Auth**: `sigv4`
- **Signature**: `def describe_fleet_advisor_lsa_analysis(x_amz_target: XAmzTargetDescribeFleetAdvisorLsaAnalysisOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeFleetAdvisorLsaAnalysisErrorBody]`
- **Error**: `DescribeFleetAdvisorLsaAnalysisErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeFleetAdvisorLsaAnalysisOrStr` | `amazon_dms/models/enums/x_amz_target_describe_fleet_advisor_lsa_analysis.py` |
| `DescribeFleetAdvisorLsaAnalysisErrorBody` | `amazon_dms/errors/describe_fleet_advisor_lsa_analysis_error.py` |

### client.aws_database_migration_service.describe_fleet_advisor_schema_object_summary

- **Route**: `POST /#DescribeFleetAdvisorSchemaObjectSummary`
- **Auth**: `sigv4`
- **Signature**: `def describe_fleet_advisor_schema_object_summary(x_amz_target: XAmzTargetDescribeFleetAdvisorSchemaObjectSummaryOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeFleetAdvisorSchemaObjectSummaryErrorBody]`
- **Error**: `DescribeFleetAdvisorSchemaObjectSummaryErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeFleetAdvisorSchemaObjectSummaryOrStr` | `amazon_dms/models/enums/x_amz_target_describe_fleet_advisor_schema_object_summary.py` |
| `DescribeFleetAdvisorSchemaObjectSummaryErrorBody` | `amazon_dms/errors/describe_fleet_advisor_schema_object_summary_error.py` |

### client.aws_database_migration_service.describe_fleet_advisor_schemas

- **Route**: `POST /#DescribeFleetAdvisorSchemas`
- **Auth**: `sigv4`
- **Signature**: `def describe_fleet_advisor_schemas(x_amz_target: XAmzTargetDescribeFleetAdvisorSchemasOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeFleetAdvisorSchemasErrorBody]`
- **Error**: `DescribeFleetAdvisorSchemasErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeFleetAdvisorSchemasOrStr` | `amazon_dms/models/enums/x_amz_target_describe_fleet_advisor_schemas.py` |
| `DescribeFleetAdvisorSchemasErrorBody` | `amazon_dms/errors/describe_fleet_advisor_schemas_error.py` |

### client.aws_database_migration_service.describe_orderable_replication_instances

- **Route**: `POST /#DescribeOrderableReplicationInstances`
- **Auth**: `sigv4`
- **Signature**: `def describe_orderable_replication_instances(x_amz_target: XAmzTargetDescribeOrderableReplicationInstancesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeOrderableReplicationInstancesOrStr` | `amazon_dms/models/enums/x_amz_target_describe_orderable_replication_instances.py` |

### client.aws_database_migration_service.describe_pending_maintenance_actions

- **Route**: `POST /#DescribePendingMaintenanceActions`
- **Auth**: `sigv4`
- **Signature**: `def describe_pending_maintenance_actions(x_amz_target: XAmzTargetDescribePendingMaintenanceActionsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribePendingMaintenanceActionsErrorBody]`
- **Error**: `DescribePendingMaintenanceActionsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribePendingMaintenanceActionsOrStr` | `amazon_dms/models/enums/x_amz_target_describe_pending_maintenance_actions.py` |
| `DescribePendingMaintenanceActionsErrorBody` | `amazon_dms/errors/describe_pending_maintenance_actions_error.py` |

### client.aws_database_migration_service.describe_recommendation_limitations

- **Route**: `POST /#DescribeRecommendationLimitations`
- **Auth**: `sigv4`
- **Signature**: `def describe_recommendation_limitations(x_amz_target: XAmzTargetDescribeRecommendationLimitationsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeRecommendationLimitationsErrorBody]`
- **Error**: `DescribeRecommendationLimitationsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeRecommendationLimitationsOrStr` | `amazon_dms/models/enums/x_amz_target_describe_recommendation_limitations.py` |
| `DescribeRecommendationLimitationsErrorBody` | `amazon_dms/errors/describe_recommendation_limitations_error.py` |

### client.aws_database_migration_service.describe_recommendations

- **Route**: `POST /#DescribeRecommendations`
- **Auth**: `sigv4`
- **Signature**: `def describe_recommendations(x_amz_target: XAmzTargetDescribeRecommendationsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeRecommendationsErrorBody]`
- **Error**: `DescribeRecommendationsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeRecommendationsOrStr` | `amazon_dms/models/enums/x_amz_target_describe_recommendations.py` |
| `DescribeRecommendationsErrorBody` | `amazon_dms/errors/describe_recommendations_error.py` |

### client.aws_database_migration_service.describe_refresh_schemas_status

- **Route**: `POST /#DescribeRefreshSchemasStatus`
- **Auth**: `sigv4`
- **Signature**: `def describe_refresh_schemas_status(x_amz_target: XAmzTargetDescribeRefreshSchemasStatusOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeRefreshSchemasStatusErrorBody]`
- **Error**: `DescribeRefreshSchemasStatusErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeRefreshSchemasStatusOrStr` | `amazon_dms/models/enums/x_amz_target_describe_refresh_schemas_status.py` |
| `DescribeRefreshSchemasStatusErrorBody` | `amazon_dms/errors/describe_refresh_schemas_status_error.py` |

### client.aws_database_migration_service.describe_replication_instance_task_logs

- **Route**: `POST /#DescribeReplicationInstanceTaskLogs`
- **Auth**: `sigv4`
- **Signature**: `def describe_replication_instance_task_logs(x_amz_target: XAmzTargetDescribeReplicationInstanceTaskLogsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeReplicationInstanceTaskLogsErrorBody]`
- **Error**: `DescribeReplicationInstanceTaskLogsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeReplicationInstanceTaskLogsOrStr` | `amazon_dms/models/enums/x_amz_target_describe_replication_instance_task_logs.py` |
| `DescribeReplicationInstanceTaskLogsErrorBody` | `amazon_dms/errors/describe_replication_instance_task_logs_error.py` |

### client.aws_database_migration_service.describe_replication_instances

- **Route**: `POST /#DescribeReplicationInstances`
- **Auth**: `sigv4`
- **Signature**: `def describe_replication_instances(x_amz_target: XAmzTargetDescribeReplicationInstancesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeReplicationInstancesErrorBody]`
- **Error**: `DescribeReplicationInstancesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeReplicationInstancesOrStr` | `amazon_dms/models/enums/x_amz_target_describe_replication_instances.py` |
| `DescribeReplicationInstancesErrorBody` | `amazon_dms/errors/describe_replication_instances_error.py` |

### client.aws_database_migration_service.describe_replication_subnet_groups

- **Route**: `POST /#DescribeReplicationSubnetGroups`
- **Auth**: `sigv4`
- **Signature**: `def describe_replication_subnet_groups(x_amz_target: XAmzTargetDescribeReplicationSubnetGroupsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeReplicationSubnetGroupsErrorBody]`
- **Error**: `DescribeReplicationSubnetGroupsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeReplicationSubnetGroupsOrStr` | `amazon_dms/models/enums/x_amz_target_describe_replication_subnet_groups.py` |
| `DescribeReplicationSubnetGroupsErrorBody` | `amazon_dms/errors/describe_replication_subnet_groups_error.py` |

### client.aws_database_migration_service.describe_replication_task_assessment_results

- **Route**: `POST /#DescribeReplicationTaskAssessmentResults`
- **Auth**: `sigv4`
- **Signature**: `def describe_replication_task_assessment_results(x_amz_target: XAmzTargetDescribeReplicationTaskAssessmentResultsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeReplicationTaskAssessmentResultsErrorBody]`
- **Error**: `DescribeReplicationTaskAssessmentResultsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeReplicationTaskAssessmentResultsOrStr` | `amazon_dms/models/enums/x_amz_target_describe_replication_task_assessment_results.py` |
| `DescribeReplicationTaskAssessmentResultsErrorBody` | `amazon_dms/errors/describe_replication_task_assessment_results_error.py` |

### client.aws_database_migration_service.describe_replication_task_assessment_runs

- **Route**: `POST /#DescribeReplicationTaskAssessmentRuns`
- **Auth**: `sigv4`
- **Signature**: `def describe_replication_task_assessment_runs(x_amz_target: XAmzTargetDescribeReplicationTaskAssessmentRunsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeReplicationTaskAssessmentRunsErrorBody]`
- **Error**: `DescribeReplicationTaskAssessmentRunsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeReplicationTaskAssessmentRunsOrStr` | `amazon_dms/models/enums/x_amz_target_describe_replication_task_assessment_runs.py` |
| `DescribeReplicationTaskAssessmentRunsErrorBody` | `amazon_dms/errors/describe_replication_task_assessment_runs_error.py` |

### client.aws_database_migration_service.describe_replication_task_individual_assessments

- **Route**: `POST /#DescribeReplicationTaskIndividualAssessments`
- **Auth**: `sigv4`
- **Signature**: `def describe_replication_task_individual_assessments(x_amz_target: XAmzTargetDescribeReplicationTaskIndividualAssessmentsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeReplicationTaskIndividualAssessmentsErrorBody]`
- **Error**: `DescribeReplicationTaskIndividualAssessmentsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeReplicationTaskIndividualAssessmentsOrStr` | `amazon_dms/models/enums/x_amz_target_describe_replication_task_individual_assessments.py` |
| `DescribeReplicationTaskIndividualAssessmentsErrorBody` | `amazon_dms/errors/describe_replication_task_individual_assessments_error.py` |

### client.aws_database_migration_service.describe_replication_tasks

- **Route**: `POST /#DescribeReplicationTasks`
- **Auth**: `sigv4`
- **Signature**: `def describe_replication_tasks(x_amz_target: XAmzTargetDescribeReplicationTasksOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeReplicationTasksErrorBody]`
- **Error**: `DescribeReplicationTasksErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeReplicationTasksOrStr` | `amazon_dms/models/enums/x_amz_target_describe_replication_tasks.py` |
| `DescribeReplicationTasksErrorBody` | `amazon_dms/errors/describe_replication_tasks_error.py` |

### client.aws_database_migration_service.describe_schemas

- **Route**: `POST /#DescribeSchemas`
- **Auth**: `sigv4`
- **Signature**: `def describe_schemas(x_amz_target: XAmzTargetDescribeSchemasOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeSchemasErrorBody]`
- **Error**: `DescribeSchemasErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeSchemasOrStr` | `amazon_dms/models/enums/x_amz_target_describe_schemas.py` |
| `DescribeSchemasErrorBody` | `amazon_dms/errors/describe_schemas_error.py` |

### client.aws_database_migration_service.describe_table_statistics

- **Route**: `POST /#DescribeTableStatistics`
- **Auth**: `sigv4`
- **Signature**: `def describe_table_statistics(x_amz_target: XAmzTargetDescribeTableStatisticsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeTableStatisticsErrorBody]`
- **Error**: `DescribeTableStatisticsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeTableStatisticsOrStr` | `amazon_dms/models/enums/x_amz_target_describe_table_statistics.py` |
| `DescribeTableStatisticsErrorBody` | `amazon_dms/errors/describe_table_statistics_error.py` |

### client.aws_database_migration_service.import_certificate

- **Route**: `POST /#ImportCertificate`
- **Auth**: `sigv4`
- **Signature**: `def import_certificate(x_amz_target: XAmzTargetImportCertificateOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ImportCertificateErrorBody]`
- **Error**: `ImportCertificateErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetImportCertificateOrStr` | `amazon_dms/models/enums/x_amz_target_import_certificate.py` |
| `ImportCertificateErrorBody` | `amazon_dms/errors/import_certificate_error.py` |

### client.aws_database_migration_service.list_tags_for_resource

- **Route**: `POST /#ListTagsForResource`
- **Auth**: `sigv4`
- **Signature**: `def list_tags_for_resource(x_amz_target: XAmzTargetListTagsForResourceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListTagsForResourceErrorBody]`
- **Error**: `ListTagsForResourceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListTagsForResourceOrStr` | `amazon_dms/models/enums/x_amz_target_list_tags_for_resource.py` |
| `ListTagsForResourceErrorBody` | `amazon_dms/errors/list_tags_for_resource_error.py` |

### client.aws_database_migration_service.modify_endpoint

- **Route**: `POST /#ModifyEndpoint`
- **Auth**: `sigv4`
- **Signature**: `def modify_endpoint(x_amz_target: XAmzTargetModifyEndpointOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ModifyEndpointErrorBody]`
- **Error**: `ModifyEndpointErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetModifyEndpointOrStr` | `amazon_dms/models/enums/x_amz_target_modify_endpoint.py` |
| `ModifyEndpointErrorBody` | `amazon_dms/errors/modify_endpoint_error.py` |

### client.aws_database_migration_service.modify_event_subscription

- **Route**: `POST /#ModifyEventSubscription`
- **Auth**: `sigv4`
- **Signature**: `def modify_event_subscription(x_amz_target: XAmzTargetModifyEventSubscriptionOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ModifyEventSubscriptionErrorBody]`
- **Error**: `ModifyEventSubscriptionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetModifyEventSubscriptionOrStr` | `amazon_dms/models/enums/x_amz_target_modify_event_subscription.py` |
| `ModifyEventSubscriptionErrorBody` | `amazon_dms/errors/modify_event_subscription_error.py` |

### client.aws_database_migration_service.modify_replication_instance

- **Route**: `POST /#ModifyReplicationInstance`
- **Auth**: `sigv4`
- **Signature**: `def modify_replication_instance(x_amz_target: XAmzTargetModifyReplicationInstanceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ModifyReplicationInstanceErrorBody]`
- **Error**: `ModifyReplicationInstanceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetModifyReplicationInstanceOrStr` | `amazon_dms/models/enums/x_amz_target_modify_replication_instance.py` |
| `ModifyReplicationInstanceErrorBody` | `amazon_dms/errors/modify_replication_instance_error.py` |

### client.aws_database_migration_service.modify_replication_subnet_group

- **Route**: `POST /#ModifyReplicationSubnetGroup`
- **Auth**: `sigv4`
- **Signature**: `def modify_replication_subnet_group(x_amz_target: XAmzTargetModifyReplicationSubnetGroupOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ModifyReplicationSubnetGroupErrorBody]`
- **Error**: `ModifyReplicationSubnetGroupErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetModifyReplicationSubnetGroupOrStr` | `amazon_dms/models/enums/x_amz_target_modify_replication_subnet_group.py` |
| `ModifyReplicationSubnetGroupErrorBody` | `amazon_dms/errors/modify_replication_subnet_group_error.py` |

### client.aws_database_migration_service.modify_replication_task

- **Route**: `POST /#ModifyReplicationTask`
- **Auth**: `sigv4`
- **Signature**: `def modify_replication_task(x_amz_target: XAmzTargetModifyReplicationTaskOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ModifyReplicationTaskErrorBody]`
- **Error**: `ModifyReplicationTaskErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetModifyReplicationTaskOrStr` | `amazon_dms/models/enums/x_amz_target_modify_replication_task.py` |
| `ModifyReplicationTaskErrorBody` | `amazon_dms/errors/modify_replication_task_error.py` |

### client.aws_database_migration_service.move_replication_task

- **Route**: `POST /#MoveReplicationTask`
- **Auth**: `sigv4`
- **Signature**: `def move_replication_task(x_amz_target: XAmzTargetMoveReplicationTaskOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, MoveReplicationTaskErrorBody]`
- **Error**: `MoveReplicationTaskErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetMoveReplicationTaskOrStr` | `amazon_dms/models/enums/x_amz_target_move_replication_task.py` |
| `MoveReplicationTaskErrorBody` | `amazon_dms/errors/move_replication_task_error.py` |

### client.aws_database_migration_service.reboot_replication_instance

- **Route**: `POST /#RebootReplicationInstance`
- **Auth**: `sigv4`
- **Signature**: `def reboot_replication_instance(x_amz_target: XAmzTargetRebootReplicationInstanceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RebootReplicationInstanceErrorBody]`
- **Error**: `RebootReplicationInstanceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetRebootReplicationInstanceOrStr` | `amazon_dms/models/enums/x_amz_target_reboot_replication_instance.py` |
| `RebootReplicationInstanceErrorBody` | `amazon_dms/errors/reboot_replication_instance_error.py` |

### client.aws_database_migration_service.refresh_schemas

- **Route**: `POST /#RefreshSchemas`
- **Auth**: `sigv4`
- **Signature**: `def refresh_schemas(x_amz_target: XAmzTargetRefreshSchemasOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RefreshSchemasErrorBody]`
- **Error**: `RefreshSchemasErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetRefreshSchemasOrStr` | `amazon_dms/models/enums/x_amz_target_refresh_schemas.py` |
| `RefreshSchemasErrorBody` | `amazon_dms/errors/refresh_schemas_error.py` |

### client.aws_database_migration_service.reload_tables

- **Route**: `POST /#ReloadTables`
- **Auth**: `sigv4`
- **Signature**: `def reload_tables(x_amz_target: XAmzTargetReloadTablesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ReloadTablesErrorBody]`
- **Error**: `ReloadTablesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetReloadTablesOrStr` | `amazon_dms/models/enums/x_amz_target_reload_tables.py` |
| `ReloadTablesErrorBody` | `amazon_dms/errors/reload_tables_error.py` |

### client.aws_database_migration_service.remove_tags_from_resource

- **Route**: `POST /#RemoveTagsFromResource`
- **Auth**: `sigv4`
- **Signature**: `def remove_tags_from_resource(x_amz_target: XAmzTargetRemoveTagsFromResourceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RemoveTagsFromResourceErrorBody]`
- **Error**: `RemoveTagsFromResourceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetRemoveTagsFromResourceOrStr` | `amazon_dms/models/enums/x_amz_target_remove_tags_from_resource.py` |
| `RemoveTagsFromResourceErrorBody` | `amazon_dms/errors/remove_tags_from_resource_error.py` |

### client.aws_database_migration_service.run_fleet_advisor_lsa_analysis

- **Route**: `POST /#RunFleetAdvisorLsaAnalysis`
- **Auth**: `sigv4`
- **Signature**: `def run_fleet_advisor_lsa_analysis(x_amz_target: XAmzTargetRunFleetAdvisorLsaAnalysisOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RunFleetAdvisorLsaAnalysisErrorBody]`
- **Error**: `RunFleetAdvisorLsaAnalysisErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetRunFleetAdvisorLsaAnalysisOrStr` | `amazon_dms/models/enums/x_amz_target_run_fleet_advisor_lsa_analysis.py` |
| `RunFleetAdvisorLsaAnalysisErrorBody` | `amazon_dms/errors/run_fleet_advisor_lsa_analysis_error.py` |

### client.aws_database_migration_service.start_recommendations

- **Route**: `POST /#StartRecommendations`
- **Auth**: `sigv4`
- **Signature**: `def start_recommendations(x_amz_target: XAmzTargetStartRecommendationsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, StartRecommendationsErrorBody]`
- **Error**: `StartRecommendationsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetStartRecommendationsOrStr` | `amazon_dms/models/enums/x_amz_target_start_recommendations.py` |
| `StartRecommendationsErrorBody` | `amazon_dms/errors/start_recommendations_error.py` |

### client.aws_database_migration_service.start_replication_task

- **Route**: `POST /#StartReplicationTask`
- **Auth**: `sigv4`
- **Signature**: `def start_replication_task(x_amz_target: XAmzTargetStartReplicationTaskOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, StartReplicationTaskErrorBody]`
- **Error**: `StartReplicationTaskErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetStartReplicationTaskOrStr` | `amazon_dms/models/enums/x_amz_target_start_replication_task.py` |
| `StartReplicationTaskErrorBody` | `amazon_dms/errors/start_replication_task_error.py` |

### client.aws_database_migration_service.start_replication_task_assessment

- **Route**: `POST /#StartReplicationTaskAssessment`
- **Auth**: `sigv4`
- **Signature**: `def start_replication_task_assessment(x_amz_target: XAmzTargetStartReplicationTaskAssessmentOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, StartReplicationTaskAssessmentErrorBody]`
- **Error**: `StartReplicationTaskAssessmentErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetStartReplicationTaskAssessmentOrStr` | `amazon_dms/models/enums/x_amz_target_start_replication_task_assessment.py` |
| `StartReplicationTaskAssessmentErrorBody` | `amazon_dms/errors/start_replication_task_assessment_error.py` |

### client.aws_database_migration_service.start_replication_task_assessment_run

- **Route**: `POST /#StartReplicationTaskAssessmentRun`
- **Auth**: `sigv4`
- **Signature**: `def start_replication_task_assessment_run(x_amz_target: XAmzTargetStartReplicationTaskAssessmentRunOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, StartReplicationTaskAssessmentRunErrorBody]`
- **Error**: `StartReplicationTaskAssessmentRunErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetStartReplicationTaskAssessmentRunOrStr` | `amazon_dms/models/enums/x_amz_target_start_replication_task_assessment_run.py` |
| `StartReplicationTaskAssessmentRunErrorBody` | `amazon_dms/errors/start_replication_task_assessment_run_error.py` |

### client.aws_database_migration_service.stop_replication_task

- **Route**: `POST /#StopReplicationTask`
- **Auth**: `sigv4`
- **Signature**: `def stop_replication_task(x_amz_target: XAmzTargetStopReplicationTaskOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, StopReplicationTaskErrorBody]`
- **Error**: `StopReplicationTaskErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetStopReplicationTaskOrStr` | `amazon_dms/models/enums/x_amz_target_stop_replication_task.py` |
| `StopReplicationTaskErrorBody` | `amazon_dms/errors/stop_replication_task_error.py` |

### client.aws_database_migration_service.test_connection

- **Route**: `POST /#TestConnection`
- **Auth**: `sigv4`
- **Signature**: `def test_connection(x_amz_target: XAmzTargetTestConnectionOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, TestConnectionErrorBody]`
- **Error**: `TestConnectionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetTestConnectionOrStr` | `amazon_dms/models/enums/x_amz_target_test_connection.py` |
| `TestConnectionErrorBody` | `amazon_dms/errors/test_connection_error.py` |

### client.aws_database_migration_service.update_subscriptions_to_event_bridge

- **Route**: `POST /#UpdateSubscriptionsToEventBridge`
- **Auth**: `sigv4`
- **Signature**: `def update_subscriptions_to_event_bridge(x_amz_target: XAmzTargetUpdateSubscriptionsToEventBridgeOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateSubscriptionsToEventBridgeErrorBody]`
- **Error**: `UpdateSubscriptionsToEventBridgeErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateSubscriptionsToEventBridgeOrStr` | `amazon_dms/models/enums/x_amz_target_update_subscriptions_to_event_bridge.py` |
| `UpdateSubscriptionsToEventBridgeErrorBody` | `amazon_dms/errors/update_subscriptions_to_event_bridge_error.py` |

