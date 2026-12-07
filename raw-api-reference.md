# Raw Reference

**Raw** endpoints, reached through `with_raw_response`, return `ApiResult[T, E]` and never raise for an API error. For the parsed endpoints, see [API Reference](api-reference.md).

> Source: [AmazonDmsClient](amazon_dms/client.py)

## AwsDatabaseMigrationService

> Source: [AwsDatabaseMigrationService](amazon_dms/apis/aws_database_migration_service.py)

<details>
<summary><code>def add_tags_to_resource(x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, AddTagsToResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Adds metadata tags to an DMS resource, including replication instance, endpoint, subnet group, and migration task. These tags can also be used with cost allocation reporting to track cost associated with DMS resources, or used in a Condition statement in an IAM policy for DMS. For more information, see Tag data type description.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_database_migration_service.with_raw_response.add_tags_to_resource(
    XAmzTarget.AMAZON_DM_SV20160101_ADD_TAGS_TO_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AddTagsToResourceErrorBody
```

**Async**

```python
result = await async_client.aws_database_migration_service.with_raw_response.add_tags_to_resource(
    XAmzTarget.AMAZON_DM_SV20160101_ADD_TAGS_TO_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AddTagsToResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetOrStr](amazon_dms/models/enums/x_amz_target.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dms/core/results.py)&#91;None, [AddTagsToResourceErrorBody](amazon_dms/errors/add_tags_to_resource_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[AddTagsToResourceErrorBody](amazon_dms/errors/add_tags_to_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_dms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def apply_pending_maintenance_action(x_amz_target: XAmzTargetApplyPendingMaintenanceActionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ApplyPendingMaintenanceActionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Applies a pending maintenance action to a resource (for example, to a replication instance).

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_database_migration_service.with_raw_response.apply_pending_maintenance_action(
    XAmzTargetApplyPendingMaintenanceAction.AMAZON_DM_SV20160101_APPLY_PENDING_MAINTENANCE_ACTION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ApplyPendingMaintenanceActionErrorBody
```

**Async**

```python
result = await async_client.aws_database_migration_service.with_raw_response.apply_pending_maintenance_action(
    XAmzTargetApplyPendingMaintenanceAction.AMAZON_DM_SV20160101_APPLY_PENDING_MAINTENANCE_ACTION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ApplyPendingMaintenanceActionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetApplyPendingMaintenanceActionOrStr](amazon_dms/models/enums/x_amz_target_apply_pending_maintenance_action.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dms/core/results.py)&#91;None, [ApplyPendingMaintenanceActionErrorBody](amazon_dms/errors/apply_pending_maintenance_action_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ApplyPendingMaintenanceActionErrorBody](amazon_dms/errors/apply_pending_maintenance_action_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_dms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def batch_start_recommendations(x_amz_target: XAmzTargetBatchStartRecommendationsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, BatchStartRecommendationsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

End of support notice: On May 20, 2026, Amazon Web Services will end support for Amazon Web Services DMS Fleet Advisor;. After May 20, 2026, you will no longer be able to access the Amazon Web Services DMS Fleet Advisor; console or Amazon Web Services DMS Fleet Advisor; resources. For more information, see Amazon Web Services DMS Fleet Advisor end of support. Starts the analysis of up to 20 source databases to recommend target engines for each source database. This is a batch version of StartRecommendations. The result of analysis of each source database is reported individually in the response. Because the batch request can result in a combination of successful and unsuccessful actions, you should check for batch errors even when the call returns an HTTP status code of 200.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_database_migration_service.with_raw_response.batch_start_recommendations(
    XAmzTargetBatchStartRecommendations.AMAZON_DM_SV20160101_BATCH_START_RECOMMENDATIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchStartRecommendationsErrorBody
```

**Async**

```python
result = await async_client.aws_database_migration_service.with_raw_response.batch_start_recommendations(
    XAmzTargetBatchStartRecommendations.AMAZON_DM_SV20160101_BATCH_START_RECOMMENDATIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchStartRecommendationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetBatchStartRecommendationsOrStr](amazon_dms/models/enums/x_amz_target_batch_start_recommendations.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dms/core/results.py)&#91;None, [BatchStartRecommendationsErrorBody](amazon_dms/errors/batch_start_recommendations_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[BatchStartRecommendationsErrorBody](amazon_dms/errors/batch_start_recommendations_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_dms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def cancel_replication_task_assessment_run(x_amz_target: XAmzTargetCancelReplicationTaskAssessmentRunOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CancelReplicationTaskAssessmentRunErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Cancels a single premigration assessment run. This operation prevents any individual assessments from running if they haven't started running. It also attempts to cancel any individual assessments that are currently running.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_database_migration_service.with_raw_response.cancel_replication_task_assessment_run(
    XAmzTargetCancelReplicationTaskAssessmentRun.AMAZON_DM_SV20160101_CANCEL_REPLICATION_TASK_ASSESSMENT_RUN
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CancelReplicationTaskAssessmentRunErrorBody
```

**Async**

```python
result = await async_client.aws_database_migration_service.with_raw_response.cancel_replication_task_assessment_run(
    XAmzTargetCancelReplicationTaskAssessmentRun.AMAZON_DM_SV20160101_CANCEL_REPLICATION_TASK_ASSESSMENT_RUN
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CancelReplicationTaskAssessmentRunErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetCancelReplicationTaskAssessmentRunOrStr](amazon_dms/models/enums/x_amz_target_cancel_replication_task_assessment_run.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dms/core/results.py)&#91;None, [CancelReplicationTaskAssessmentRunErrorBody](amazon_dms/errors/cancel_replication_task_assessment_run_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CancelReplicationTaskAssessmentRunErrorBody](amazon_dms/errors/cancel_replication_task_assessment_run_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_dms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_endpoint(x_amz_target: XAmzTargetCreateEndpointOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateEndpointErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates an endpoint using the provided settings. For a MySQL source or target endpoint, don't explicitly specify the database using the DatabaseName request parameter on the CreateEndpoint API call. Specifying DatabaseName when you create a MySQL endpoint replicates all the task tables to this single database. For MySQL endpoints, you specify the database only when you specify the schema in the table-mapping rules of the DMS task.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_database_migration_service.with_raw_response.create_endpoint(
    XAmzTargetCreateEndpoint.AMAZON_DM_SV20160101_CREATE_ENDPOINT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateEndpointErrorBody
```

**Async**

```python
result = await async_client.aws_database_migration_service.with_raw_response.create_endpoint(
    XAmzTargetCreateEndpoint.AMAZON_DM_SV20160101_CREATE_ENDPOINT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateEndpointErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetCreateEndpointOrStr](amazon_dms/models/enums/x_amz_target_create_endpoint.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dms/core/results.py)&#91;None, [CreateEndpointErrorBody](amazon_dms/errors/create_endpoint_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateEndpointErrorBody](amazon_dms/errors/create_endpoint_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_dms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_event_subscription(x_amz_target: XAmzTargetCreateEventSubscriptionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateEventSubscriptionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates an DMS event notification subscription. You can specify the type of source (SourceType) you want to be notified of, provide a list of DMS source IDs (SourceIds) that triggers the events, and provide a list of event categories (EventCategories) for events you want to be notified of. If you specify both the SourceType and SourceIds, such as SourceType = replication-instance and SourceIdentifier = my-replinstance, you will be notified of all the replication instance events for the specified source. If you specify a SourceType but don't specify a SourceIdentifier, you receive notice of the events for that source type for all your DMS sources. If you don't specify either SourceType nor SourceIdentifier, you will be notified of events generated from all DMS sources belonging to your customer account. For more information about DMS events, see Working with Events and Notifications in the Database Migration Service User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_database_migration_service.with_raw_response.create_event_subscription(
    XAmzTargetCreateEventSubscription.AMAZON_DM_SV20160101_CREATE_EVENT_SUBSCRIPTION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateEventSubscriptionErrorBody
```

**Async**

```python
result = await async_client.aws_database_migration_service.with_raw_response.create_event_subscription(
    XAmzTargetCreateEventSubscription.AMAZON_DM_SV20160101_CREATE_EVENT_SUBSCRIPTION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateEventSubscriptionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetCreateEventSubscriptionOrStr](amazon_dms/models/enums/x_amz_target_create_event_subscription.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dms/core/results.py)&#91;None, [CreateEventSubscriptionErrorBody](amazon_dms/errors/create_event_subscription_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateEventSubscriptionErrorBody](amazon_dms/errors/create_event_subscription_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_dms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_fleet_advisor_collector(x_amz_target: XAmzTargetCreateFleetAdvisorCollectorOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateFleetAdvisorCollectorErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

End of support notice: On May 20, 2026, Amazon Web Services will end support for Amazon Web Services DMS Fleet Advisor;. After May 20, 2026, you will no longer be able to access the Amazon Web Services DMS Fleet Advisor; console or Amazon Web Services DMS Fleet Advisor; resources. For more information, see Amazon Web Services DMS Fleet Advisor end of support. Creates a Fleet Advisor collector using the specified parameters.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_database_migration_service.with_raw_response.create_fleet_advisor_collector(
    XAmzTargetCreateFleetAdvisorCollector.AMAZON_DM_SV20160101_CREATE_FLEET_ADVISOR_COLLECTOR
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateFleetAdvisorCollectorErrorBody
```

**Async**

```python
result = await async_client.aws_database_migration_service.with_raw_response.create_fleet_advisor_collector(
    XAmzTargetCreateFleetAdvisorCollector.AMAZON_DM_SV20160101_CREATE_FLEET_ADVISOR_COLLECTOR
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateFleetAdvisorCollectorErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetCreateFleetAdvisorCollectorOrStr](amazon_dms/models/enums/x_amz_target_create_fleet_advisor_collector.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dms/core/results.py)&#91;None, [CreateFleetAdvisorCollectorErrorBody](amazon_dms/errors/create_fleet_advisor_collector_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateFleetAdvisorCollectorErrorBody](amazon_dms/errors/create_fleet_advisor_collector_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_dms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_replication_instance(x_amz_target: XAmzTargetCreateReplicationInstanceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateReplicationInstanceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates the replication instance using the specified parameters. DMS requires that your account have certain roles with appropriate permissions before you can create a replication instance. For information on the required roles, see Creating the IAM Roles to Use With the CLI and DMS API. For information on the required permissions, see IAM Permissions Needed to Use DMS. If you don't specify a version when creating a replication instance, DMS will create the instance using the default engine version. For information about the default engine version, see Release Notes.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_database_migration_service.with_raw_response.create_replication_instance(
    XAmzTargetCreateReplicationInstance.AMAZON_DM_SV20160101_CREATE_REPLICATION_INSTANCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateReplicationInstanceErrorBody
```

**Async**

```python
result = await async_client.aws_database_migration_service.with_raw_response.create_replication_instance(
    XAmzTargetCreateReplicationInstance.AMAZON_DM_SV20160101_CREATE_REPLICATION_INSTANCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateReplicationInstanceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetCreateReplicationInstanceOrStr](amazon_dms/models/enums/x_amz_target_create_replication_instance.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dms/core/results.py)&#91;None, [CreateReplicationInstanceErrorBody](amazon_dms/errors/create_replication_instance_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateReplicationInstanceErrorBody](amazon_dms/errors/create_replication_instance_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_dms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_replication_subnet_group(x_amz_target: XAmzTargetCreateReplicationSubnetGroupOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateReplicationSubnetGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a replication subnet group given a list of the subnet IDs in a VPC. The VPC needs to have at least one subnet in at least two availability zones in the Amazon Web Services Region, otherwise the service will throw a ReplicationSubnetGroupDoesNotCoverEnoughAZs exception. If a replication subnet group exists in your Amazon Web Services account, the CreateReplicationSubnetGroup action returns the following error message: The Replication Subnet Group already exists. In this case, delete the existing replication subnet group. To do so, use the DeleteReplicationSubnetGroup action. Optionally, choose Subnet groups in the DMS console, then choose your subnet group. Next, choose Delete from Actions.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_database_migration_service.with_raw_response.create_replication_subnet_group(
    XAmzTargetCreateReplicationSubnetGroup.AMAZON_DM_SV20160101_CREATE_REPLICATION_SUBNET_GROUP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateReplicationSubnetGroupErrorBody
```

**Async**

```python
result = await async_client.aws_database_migration_service.with_raw_response.create_replication_subnet_group(
    XAmzTargetCreateReplicationSubnetGroup.AMAZON_DM_SV20160101_CREATE_REPLICATION_SUBNET_GROUP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateReplicationSubnetGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetCreateReplicationSubnetGroupOrStr](amazon_dms/models/enums/x_amz_target_create_replication_subnet_group.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dms/core/results.py)&#91;None, [CreateReplicationSubnetGroupErrorBody](amazon_dms/errors/create_replication_subnet_group_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateReplicationSubnetGroupErrorBody](amazon_dms/errors/create_replication_subnet_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_dms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_replication_task(x_amz_target: XAmzTargetCreateReplicationTaskOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateReplicationTaskErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a replication task using the specified parameters.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_database_migration_service.with_raw_response.create_replication_task(
    XAmzTargetCreateReplicationTask.AMAZON_DM_SV20160101_CREATE_REPLICATION_TASK
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateReplicationTaskErrorBody
```

**Async**

```python
result = await async_client.aws_database_migration_service.with_raw_response.create_replication_task(
    XAmzTargetCreateReplicationTask.AMAZON_DM_SV20160101_CREATE_REPLICATION_TASK
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateReplicationTaskErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetCreateReplicationTaskOrStr](amazon_dms/models/enums/x_amz_target_create_replication_task.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dms/core/results.py)&#91;None, [CreateReplicationTaskErrorBody](amazon_dms/errors/create_replication_task_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateReplicationTaskErrorBody](amazon_dms/errors/create_replication_task_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_dms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_certificate(x_amz_target: XAmzTargetDeleteCertificateOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteCertificateErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the specified certificate.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_database_migration_service.with_raw_response.delete_certificate(
    XAmzTargetDeleteCertificate.AMAZON_DM_SV20160101_DELETE_CERTIFICATE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteCertificateErrorBody
```

**Async**

```python
result = await async_client.aws_database_migration_service.with_raw_response.delete_certificate(
    XAmzTargetDeleteCertificate.AMAZON_DM_SV20160101_DELETE_CERTIFICATE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteCertificateErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteCertificateOrStr](amazon_dms/models/enums/x_amz_target_delete_certificate.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dms/core/results.py)&#91;None, [DeleteCertificateErrorBody](amazon_dms/errors/delete_certificate_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteCertificateErrorBody](amazon_dms/errors/delete_certificate_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_dms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_connection(x_amz_target: XAmzTargetDeleteConnectionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteConnectionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the connection between a replication instance and an endpoint.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_database_migration_service.with_raw_response.delete_connection(
    XAmzTargetDeleteConnection.AMAZON_DM_SV20160101_DELETE_CONNECTION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteConnectionErrorBody
```

**Async**

```python
result = await async_client.aws_database_migration_service.with_raw_response.delete_connection(
    XAmzTargetDeleteConnection.AMAZON_DM_SV20160101_DELETE_CONNECTION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteConnectionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteConnectionOrStr](amazon_dms/models/enums/x_amz_target_delete_connection.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dms/core/results.py)&#91;None, [DeleteConnectionErrorBody](amazon_dms/errors/delete_connection_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteConnectionErrorBody](amazon_dms/errors/delete_connection_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_dms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_endpoint(x_amz_target: XAmzTargetDeleteEndpointOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteEndpointErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the specified endpoint. All tasks associated with the endpoint must be deleted before you can delete the endpoint.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_database_migration_service.with_raw_response.delete_endpoint(
    XAmzTargetDeleteEndpoint.AMAZON_DM_SV20160101_DELETE_ENDPOINT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteEndpointErrorBody
```

**Async**

```python
result = await async_client.aws_database_migration_service.with_raw_response.delete_endpoint(
    XAmzTargetDeleteEndpoint.AMAZON_DM_SV20160101_DELETE_ENDPOINT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteEndpointErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteEndpointOrStr](amazon_dms/models/enums/x_amz_target_delete_endpoint.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dms/core/results.py)&#91;None, [DeleteEndpointErrorBody](amazon_dms/errors/delete_endpoint_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteEndpointErrorBody](amazon_dms/errors/delete_endpoint_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_dms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_event_subscription(x_amz_target: XAmzTargetDeleteEventSubscriptionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteEventSubscriptionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes an DMS event subscription.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_database_migration_service.with_raw_response.delete_event_subscription(
    XAmzTargetDeleteEventSubscription.AMAZON_DM_SV20160101_DELETE_EVENT_SUBSCRIPTION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteEventSubscriptionErrorBody
```

**Async**

```python
result = await async_client.aws_database_migration_service.with_raw_response.delete_event_subscription(
    XAmzTargetDeleteEventSubscription.AMAZON_DM_SV20160101_DELETE_EVENT_SUBSCRIPTION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteEventSubscriptionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteEventSubscriptionOrStr](amazon_dms/models/enums/x_amz_target_delete_event_subscription.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dms/core/results.py)&#91;None, [DeleteEventSubscriptionErrorBody](amazon_dms/errors/delete_event_subscription_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteEventSubscriptionErrorBody](amazon_dms/errors/delete_event_subscription_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_dms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_fleet_advisor_collector(x_amz_target: XAmzTargetDeleteFleetAdvisorCollectorOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteFleetAdvisorCollectorErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

End of support notice: On May 20, 2026, Amazon Web Services will end support for Amazon Web Services DMS Fleet Advisor;. After May 20, 2026, you will no longer be able to access the Amazon Web Services DMS Fleet Advisor; console or Amazon Web Services DMS Fleet Advisor; resources. For more information, see Amazon Web Services DMS Fleet Advisor end of support. Deletes the specified Fleet Advisor collector.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_database_migration_service.with_raw_response.delete_fleet_advisor_collector(
    XAmzTargetDeleteFleetAdvisorCollector.AMAZON_DM_SV20160101_DELETE_FLEET_ADVISOR_COLLECTOR
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteFleetAdvisorCollectorErrorBody
```

**Async**

```python
result = await async_client.aws_database_migration_service.with_raw_response.delete_fleet_advisor_collector(
    XAmzTargetDeleteFleetAdvisorCollector.AMAZON_DM_SV20160101_DELETE_FLEET_ADVISOR_COLLECTOR
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteFleetAdvisorCollectorErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteFleetAdvisorCollectorOrStr](amazon_dms/models/enums/x_amz_target_delete_fleet_advisor_collector.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dms/core/results.py)&#91;None, [DeleteFleetAdvisorCollectorErrorBody](amazon_dms/errors/delete_fleet_advisor_collector_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteFleetAdvisorCollectorErrorBody](amazon_dms/errors/delete_fleet_advisor_collector_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_dms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_fleet_advisor_databases(x_amz_target: XAmzTargetDeleteFleetAdvisorDatabasesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteFleetAdvisorDatabasesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

End of support notice: On May 20, 2026, Amazon Web Services will end support for Amazon Web Services DMS Fleet Advisor;. After May 20, 2026, you will no longer be able to access the Amazon Web Services DMS Fleet Advisor; console or Amazon Web Services DMS Fleet Advisor; resources. For more information, see Amazon Web Services DMS Fleet Advisor end of support. Deletes the specified Fleet Advisor collector databases.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_database_migration_service.with_raw_response.delete_fleet_advisor_databases(
    XAmzTargetDeleteFleetAdvisorDatabases.AMAZON_DM_SV20160101_DELETE_FLEET_ADVISOR_DATABASES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteFleetAdvisorDatabasesErrorBody
```

**Async**

```python
result = await async_client.aws_database_migration_service.with_raw_response.delete_fleet_advisor_databases(
    XAmzTargetDeleteFleetAdvisorDatabases.AMAZON_DM_SV20160101_DELETE_FLEET_ADVISOR_DATABASES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteFleetAdvisorDatabasesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteFleetAdvisorDatabasesOrStr](amazon_dms/models/enums/x_amz_target_delete_fleet_advisor_databases.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dms/core/results.py)&#91;None, [DeleteFleetAdvisorDatabasesErrorBody](amazon_dms/errors/delete_fleet_advisor_databases_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteFleetAdvisorDatabasesErrorBody](amazon_dms/errors/delete_fleet_advisor_databases_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_dms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_replication_instance(x_amz_target: XAmzTargetDeleteReplicationInstanceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteReplicationInstanceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the specified replication instance. You must delete any migration tasks that are associated with the replication instance before you can delete it.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_database_migration_service.with_raw_response.delete_replication_instance(
    XAmzTargetDeleteReplicationInstance.AMAZON_DM_SV20160101_DELETE_REPLICATION_INSTANCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteReplicationInstanceErrorBody
```

**Async**

```python
result = await async_client.aws_database_migration_service.with_raw_response.delete_replication_instance(
    XAmzTargetDeleteReplicationInstance.AMAZON_DM_SV20160101_DELETE_REPLICATION_INSTANCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteReplicationInstanceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteReplicationInstanceOrStr](amazon_dms/models/enums/x_amz_target_delete_replication_instance.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dms/core/results.py)&#91;None, [DeleteReplicationInstanceErrorBody](amazon_dms/errors/delete_replication_instance_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteReplicationInstanceErrorBody](amazon_dms/errors/delete_replication_instance_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_dms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_replication_subnet_group(x_amz_target: XAmzTargetDeleteReplicationSubnetGroupOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteReplicationSubnetGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a subnet group.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_database_migration_service.with_raw_response.delete_replication_subnet_group(
    XAmzTargetDeleteReplicationSubnetGroup.AMAZON_DM_SV20160101_DELETE_REPLICATION_SUBNET_GROUP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteReplicationSubnetGroupErrorBody
```

**Async**

```python
result = await async_client.aws_database_migration_service.with_raw_response.delete_replication_subnet_group(
    XAmzTargetDeleteReplicationSubnetGroup.AMAZON_DM_SV20160101_DELETE_REPLICATION_SUBNET_GROUP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteReplicationSubnetGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteReplicationSubnetGroupOrStr](amazon_dms/models/enums/x_amz_target_delete_replication_subnet_group.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dms/core/results.py)&#91;None, [DeleteReplicationSubnetGroupErrorBody](amazon_dms/errors/delete_replication_subnet_group_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteReplicationSubnetGroupErrorBody](amazon_dms/errors/delete_replication_subnet_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_dms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_replication_task(x_amz_target: XAmzTargetDeleteReplicationTaskOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteReplicationTaskErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the specified replication task.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_database_migration_service.with_raw_response.delete_replication_task(
    XAmzTargetDeleteReplicationTask.AMAZON_DM_SV20160101_DELETE_REPLICATION_TASK
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteReplicationTaskErrorBody
```

**Async**

```python
result = await async_client.aws_database_migration_service.with_raw_response.delete_replication_task(
    XAmzTargetDeleteReplicationTask.AMAZON_DM_SV20160101_DELETE_REPLICATION_TASK
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteReplicationTaskErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteReplicationTaskOrStr](amazon_dms/models/enums/x_amz_target_delete_replication_task.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dms/core/results.py)&#91;None, [DeleteReplicationTaskErrorBody](amazon_dms/errors/delete_replication_task_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteReplicationTaskErrorBody](amazon_dms/errors/delete_replication_task_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_dms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_replication_task_assessment_run(x_amz_target: XAmzTargetDeleteReplicationTaskAssessmentRunOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteReplicationTaskAssessmentRunErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the record of a single premigration assessment run. This operation removes all metadata that DMS maintains about this assessment run. However, the operation leaves untouched all information about this assessment run that is stored in your Amazon S3 bucket.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_database_migration_service.with_raw_response.delete_replication_task_assessment_run(
    XAmzTargetDeleteReplicationTaskAssessmentRun.AMAZON_DM_SV20160101_DELETE_REPLICATION_TASK_ASSESSMENT_RUN
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteReplicationTaskAssessmentRunErrorBody
```

**Async**

```python
result = await async_client.aws_database_migration_service.with_raw_response.delete_replication_task_assessment_run(
    XAmzTargetDeleteReplicationTaskAssessmentRun.AMAZON_DM_SV20160101_DELETE_REPLICATION_TASK_ASSESSMENT_RUN
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteReplicationTaskAssessmentRunErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteReplicationTaskAssessmentRunOrStr](amazon_dms/models/enums/x_amz_target_delete_replication_task_assessment_run.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dms/core/results.py)&#91;None, [DeleteReplicationTaskAssessmentRunErrorBody](amazon_dms/errors/delete_replication_task_assessment_run_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteReplicationTaskAssessmentRunErrorBody](amazon_dms/errors/delete_replication_task_assessment_run_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_dms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_account_attributes(x_amz_target: XAmzTargetDescribeAccountAttributesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists all of the DMS attributes for a customer account. These attributes include DMS quotas for the account and a unique account identifier in a particular DMS region. DMS quotas include a list of resource quotas supported by the account, such as the number of replication instances allowed. The description for each resource quota, includes the quota name, current usage toward that quota, and the quota's maximum value. DMS uses the unique account identifier to name each artifact used by DMS in the given region. This command does not take any parameters.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_database_migration_service.with_raw_response.describe_account_attributes(
    XAmzTargetDescribeAccountAttributes.AMAZON_DM_SV20160101_DESCRIBE_ACCOUNT_ATTRIBUTES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.aws_database_migration_service.with_raw_response.describe_account_attributes(
    XAmzTargetDescribeAccountAttributes.AMAZON_DM_SV20160101_DESCRIBE_ACCOUNT_ATTRIBUTES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeAccountAttributesOrStr](amazon_dms/models/enums/x_amz_target_describe_account_attributes.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dms/core/results.py)&#91;None, [RawError](amazon_dms/core/results.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RawError](amazon_dms/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_applicable_individual_assessments(x_amz_target: XAmzTargetDescribeApplicableIndividualAssessmentsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeApplicableIndividualAssessmentsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Provides a list of individual assessments that you can specify for a new premigration assessment run, given one or more parameters. If you specify an existing migration task, this operation provides the default individual assessments you can specify for that task. Otherwise, the specified parameters model elements of a possible migration task on which to base a premigration assessment run. To use these migration task modeling parameters, you must specify an existing replication instance, a source database engine, a target database engine, and a migration type. This combination of parameters potentially limits the default individual assessments available for an assessment run created for a corresponding migration task. If you specify no parameters, this operation provides a list of all possible individual assessments that you can specify for an assessment run. If you specify any one of the task modeling parameters, you must specify all of them or the operation cannot provide a list of individual assessments. The only parameter that you can specify alone is for an existing migration task. The specified task definition then determines the default list of individual assessments that yo

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_database_migration_service.with_raw_response.describe_applicable_individual_assessments(
    XAmzTargetDescribeApplicableIndividualAssessments.AMAZON_DM_SV20160101_DESCRIBE_APPLICABLE_INDIVIDUAL_ASSESSMENTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeApplicableIndividualAssessmentsErrorBody
```

**Async**

```python
result = await async_client.aws_database_migration_service.with_raw_response.describe_applicable_individual_assessments(
    XAmzTargetDescribeApplicableIndividualAssessments.AMAZON_DM_SV20160101_DESCRIBE_APPLICABLE_INDIVIDUAL_ASSESSMENTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeApplicableIndividualAssessmentsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeApplicableIndividualAssessmentsOrStr](amazon_dms/models/enums/x_amz_target_describe_applicable_individual_assessments.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dms/core/results.py)&#91;None, [DescribeApplicableIndividualAssessmentsErrorBody](amazon_dms/errors/describe_applicable_individual_assessments_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeApplicableIndividualAssessmentsErrorBody](amazon_dms/errors/describe_applicable_individual_assessments_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_dms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_certificates(x_amz_target: XAmzTargetDescribeCertificatesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeCertificatesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Provides a description of the certificate.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_database_migration_service.with_raw_response.describe_certificates(
    XAmzTargetDescribeCertificates.AMAZON_DM_SV20160101_DESCRIBE_CERTIFICATES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeCertificatesErrorBody
```

**Async**

```python
result = await async_client.aws_database_migration_service.with_raw_response.describe_certificates(
    XAmzTargetDescribeCertificates.AMAZON_DM_SV20160101_DESCRIBE_CERTIFICATES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeCertificatesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeCertificatesOrStr](amazon_dms/models/enums/x_amz_target_describe_certificates.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dms/core/results.py)&#91;None, [DescribeCertificatesErrorBody](amazon_dms/errors/describe_certificates_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeCertificatesErrorBody](amazon_dms/errors/describe_certificates_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_dms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_connections(x_amz_target: XAmzTargetDescribeConnectionsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeConnectionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Describes the status of the connections that have been made between the replication instance and an endpoint. Connections are created when you test an endpoint.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_database_migration_service.with_raw_response.describe_connections(
    XAmzTargetDescribeConnections.AMAZON_DM_SV20160101_DESCRIBE_CONNECTIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeConnectionsErrorBody
```

**Async**

```python
result = await async_client.aws_database_migration_service.with_raw_response.describe_connections(
    XAmzTargetDescribeConnections.AMAZON_DM_SV20160101_DESCRIBE_CONNECTIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeConnectionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeConnectionsOrStr](amazon_dms/models/enums/x_amz_target_describe_connections.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dms/core/results.py)&#91;None, [DescribeConnectionsErrorBody](amazon_dms/errors/describe_connections_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeConnectionsErrorBody](amazon_dms/errors/describe_connections_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_dms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_endpoint_settings(x_amz_target: XAmzTargetDescribeEndpointSettingsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about the possible endpoint settings available when you create an endpoint for a specific database engine.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_database_migration_service.with_raw_response.describe_endpoint_settings(
    XAmzTargetDescribeEndpointSettings.AMAZON_DM_SV20160101_DESCRIBE_ENDPOINT_SETTINGS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.aws_database_migration_service.with_raw_response.describe_endpoint_settings(
    XAmzTargetDescribeEndpointSettings.AMAZON_DM_SV20160101_DESCRIBE_ENDPOINT_SETTINGS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeEndpointSettingsOrStr](amazon_dms/models/enums/x_amz_target_describe_endpoint_settings.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dms/core/results.py)&#91;None, [RawError](amazon_dms/core/results.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RawError](amazon_dms/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_endpoint_types(x_amz_target: XAmzTargetDescribeEndpointTypesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about the type of endpoints available.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_database_migration_service.with_raw_response.describe_endpoint_types(
    XAmzTargetDescribeEndpointTypes.AMAZON_DM_SV20160101_DESCRIBE_ENDPOINT_TYPES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.aws_database_migration_service.with_raw_response.describe_endpoint_types(
    XAmzTargetDescribeEndpointTypes.AMAZON_DM_SV20160101_DESCRIBE_ENDPOINT_TYPES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeEndpointTypesOrStr](amazon_dms/models/enums/x_amz_target_describe_endpoint_types.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dms/core/results.py)&#91;None, [RawError](amazon_dms/core/results.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RawError](amazon_dms/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_endpoints(x_amz_target: XAmzTargetDescribeEndpointsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeEndpointsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about the endpoints for your account in the current region.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_database_migration_service.with_raw_response.describe_endpoints(
    XAmzTargetDescribeEndpoints.AMAZON_DM_SV20160101_DESCRIBE_ENDPOINTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeEndpointsErrorBody
```

**Async**

```python
result = await async_client.aws_database_migration_service.with_raw_response.describe_endpoints(
    XAmzTargetDescribeEndpoints.AMAZON_DM_SV20160101_DESCRIBE_ENDPOINTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeEndpointsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeEndpointsOrStr](amazon_dms/models/enums/x_amz_target_describe_endpoints.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dms/core/results.py)&#91;None, [DescribeEndpointsErrorBody](amazon_dms/errors/describe_endpoints_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeEndpointsErrorBody](amazon_dms/errors/describe_endpoints_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_dms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_event_categories(x_amz_target: XAmzTargetDescribeEventCategoriesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists categories for all event source types, or, if specified, for a specified source type. You can see a list of the event categories and source types in Working with Events and Notifications in the Database Migration Service User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_database_migration_service.with_raw_response.describe_event_categories(
    XAmzTargetDescribeEventCategories.AMAZON_DM_SV20160101_DESCRIBE_EVENT_CATEGORIES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.aws_database_migration_service.with_raw_response.describe_event_categories(
    XAmzTargetDescribeEventCategories.AMAZON_DM_SV20160101_DESCRIBE_EVENT_CATEGORIES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeEventCategoriesOrStr](amazon_dms/models/enums/x_amz_target_describe_event_categories.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dms/core/results.py)&#91;None, [RawError](amazon_dms/core/results.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RawError](amazon_dms/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_event_subscriptions(x_amz_target: XAmzTargetDescribeEventSubscriptionsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeEventSubscriptionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists all the event subscriptions for a customer account. The description of a subscription includes SubscriptionName, SNSTopicARN, CustomerID, SourceType, SourceID, CreationTime, and Status. If you specify SubscriptionName, this action lists the description for that subscription.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_database_migration_service.with_raw_response.describe_event_subscriptions(
    XAmzTargetDescribeEventSubscriptions.AMAZON_DM_SV20160101_DESCRIBE_EVENT_SUBSCRIPTIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeEventSubscriptionsErrorBody
```

**Async**

```python
result = await async_client.aws_database_migration_service.with_raw_response.describe_event_subscriptions(
    XAmzTargetDescribeEventSubscriptions.AMAZON_DM_SV20160101_DESCRIBE_EVENT_SUBSCRIPTIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeEventSubscriptionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeEventSubscriptionsOrStr](amazon_dms/models/enums/x_amz_target_describe_event_subscriptions.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dms/core/results.py)&#91;None, [DescribeEventSubscriptionsErrorBody](amazon_dms/errors/describe_event_subscriptions_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeEventSubscriptionsErrorBody](amazon_dms/errors/describe_event_subscriptions_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_dms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_events(x_amz_target: XAmzTargetDescribeEventsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists events for a given source identifier and source type. You can also specify a start and end time. For more information on DMS events, see Working with Events and Notifications in the Database Migration Service User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_database_migration_service.with_raw_response.describe_events(
    XAmzTargetDescribeEvents.AMAZON_DM_SV20160101_DESCRIBE_EVENTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.aws_database_migration_service.with_raw_response.describe_events(
    XAmzTargetDescribeEvents.AMAZON_DM_SV20160101_DESCRIBE_EVENTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeEventsOrStr](amazon_dms/models/enums/x_amz_target_describe_events.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dms/core/results.py)&#91;None, [RawError](amazon_dms/core/results.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RawError](amazon_dms/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_fleet_advisor_collectors(x_amz_target: XAmzTargetDescribeFleetAdvisorCollectorsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeFleetAdvisorCollectorsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

End of support notice: On May 20, 2026, Amazon Web Services will end support for Amazon Web Services DMS Fleet Advisor;. After May 20, 2026, you will no longer be able to access the Amazon Web Services DMS Fleet Advisor; console or Amazon Web Services DMS Fleet Advisor; resources. For more information, see Amazon Web Services DMS Fleet Advisor end of support. Returns a list of the Fleet Advisor collectors in your account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_database_migration_service.with_raw_response.describe_fleet_advisor_collectors(
    XAmzTargetDescribeFleetAdvisorCollectors.AMAZON_DM_SV20160101_DESCRIBE_FLEET_ADVISOR_COLLECTORS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeFleetAdvisorCollectorsErrorBody
```

**Async**

```python
result = await async_client.aws_database_migration_service.with_raw_response.describe_fleet_advisor_collectors(
    XAmzTargetDescribeFleetAdvisorCollectors.AMAZON_DM_SV20160101_DESCRIBE_FLEET_ADVISOR_COLLECTORS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeFleetAdvisorCollectorsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeFleetAdvisorCollectorsOrStr](amazon_dms/models/enums/x_amz_target_describe_fleet_advisor_collectors.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dms/core/results.py)&#91;None, [DescribeFleetAdvisorCollectorsErrorBody](amazon_dms/errors/describe_fleet_advisor_collectors_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeFleetAdvisorCollectorsErrorBody](amazon_dms/errors/describe_fleet_advisor_collectors_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_dms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_fleet_advisor_databases(x_amz_target: XAmzTargetDescribeFleetAdvisorDatabasesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeFleetAdvisorDatabasesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

End of support notice: On May 20, 2026, Amazon Web Services will end support for Amazon Web Services DMS Fleet Advisor;. After May 20, 2026, you will no longer be able to access the Amazon Web Services DMS Fleet Advisor; console or Amazon Web Services DMS Fleet Advisor; resources. For more information, see Amazon Web Services DMS Fleet Advisor end of support. Returns a list of Fleet Advisor databases in your account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_database_migration_service.with_raw_response.describe_fleet_advisor_databases(
    XAmzTargetDescribeFleetAdvisorDatabases.AMAZON_DM_SV20160101_DESCRIBE_FLEET_ADVISOR_DATABASES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeFleetAdvisorDatabasesErrorBody
```

**Async**

```python
result = await async_client.aws_database_migration_service.with_raw_response.describe_fleet_advisor_databases(
    XAmzTargetDescribeFleetAdvisorDatabases.AMAZON_DM_SV20160101_DESCRIBE_FLEET_ADVISOR_DATABASES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeFleetAdvisorDatabasesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeFleetAdvisorDatabasesOrStr](amazon_dms/models/enums/x_amz_target_describe_fleet_advisor_databases.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dms/core/results.py)&#91;None, [DescribeFleetAdvisorDatabasesErrorBody](amazon_dms/errors/describe_fleet_advisor_databases_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeFleetAdvisorDatabasesErrorBody](amazon_dms/errors/describe_fleet_advisor_databases_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_dms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_fleet_advisor_lsa_analysis(x_amz_target: XAmzTargetDescribeFleetAdvisorLsaAnalysisOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeFleetAdvisorLsaAnalysisErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

End of support notice: On May 20, 2026, Amazon Web Services will end support for Amazon Web Services DMS Fleet Advisor;. After May 20, 2026, you will no longer be able to access the Amazon Web Services DMS Fleet Advisor; console or Amazon Web Services DMS Fleet Advisor; resources. For more information, see Amazon Web Services DMS Fleet Advisor end of support. Provides descriptions of large-scale assessment (LSA) analyses produced by your Fleet Advisor collectors.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_database_migration_service.with_raw_response.describe_fleet_advisor_lsa_analysis(
    XAmzTargetDescribeFleetAdvisorLsaAnalysis.AMAZON_DM_SV20160101_DESCRIBE_FLEET_ADVISOR_LSA_ANALYSIS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeFleetAdvisorLsaAnalysisErrorBody
```

**Async**

```python
result = await async_client.aws_database_migration_service.with_raw_response.describe_fleet_advisor_lsa_analysis(
    XAmzTargetDescribeFleetAdvisorLsaAnalysis.AMAZON_DM_SV20160101_DESCRIBE_FLEET_ADVISOR_LSA_ANALYSIS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeFleetAdvisorLsaAnalysisErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeFleetAdvisorLsaAnalysisOrStr](amazon_dms/models/enums/x_amz_target_describe_fleet_advisor_lsa_analysis.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dms/core/results.py)&#91;None, [DescribeFleetAdvisorLsaAnalysisErrorBody](amazon_dms/errors/describe_fleet_advisor_lsa_analysis_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeFleetAdvisorLsaAnalysisErrorBody](amazon_dms/errors/describe_fleet_advisor_lsa_analysis_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_dms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_fleet_advisor_schema_object_summary(x_amz_target: XAmzTargetDescribeFleetAdvisorSchemaObjectSummaryOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeFleetAdvisorSchemaObjectSummaryErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

End of support notice: On May 20, 2026, Amazon Web Services will end support for Amazon Web Services DMS Fleet Advisor;. After May 20, 2026, you will no longer be able to access the Amazon Web Services DMS Fleet Advisor; console or Amazon Web Services DMS Fleet Advisor; resources. For more information, see Amazon Web Services DMS Fleet Advisor end of support. Provides descriptions of the schemas discovered by your Fleet Advisor collectors.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_database_migration_service.with_raw_response.describe_fleet_advisor_schema_object_summary(
    XAmzTargetDescribeFleetAdvisorSchemaObjectSummary.AMAZON_DM_SV20160101_DESCRIBE_FLEET_ADVISOR_SCHEMA_OBJECT_SUMMARY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeFleetAdvisorSchemaObjectSummaryErrorBody
```

**Async**

```python
result = await async_client.aws_database_migration_service.with_raw_response.describe_fleet_advisor_schema_object_summary(
    XAmzTargetDescribeFleetAdvisorSchemaObjectSummary.AMAZON_DM_SV20160101_DESCRIBE_FLEET_ADVISOR_SCHEMA_OBJECT_SUMMARY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeFleetAdvisorSchemaObjectSummaryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeFleetAdvisorSchemaObjectSummaryOrStr](amazon_dms/models/enums/x_amz_target_describe_fleet_advisor_schema_object_summary.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dms/core/results.py)&#91;None, [DescribeFleetAdvisorSchemaObjectSummaryErrorBody](amazon_dms/errors/describe_fleet_advisor_schema_object_summary_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeFleetAdvisorSchemaObjectSummaryErrorBody](amazon_dms/errors/describe_fleet_advisor_schema_object_summary_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_dms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_fleet_advisor_schemas(x_amz_target: XAmzTargetDescribeFleetAdvisorSchemasOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeFleetAdvisorSchemasErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

End of support notice: On May 20, 2026, Amazon Web Services will end support for Amazon Web Services DMS Fleet Advisor;. After May 20, 2026, you will no longer be able to access the Amazon Web Services DMS Fleet Advisor; console or Amazon Web Services DMS Fleet Advisor; resources. For more information, see Amazon Web Services DMS Fleet Advisor end of support. Returns a list of schemas detected by Fleet Advisor Collectors in your account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_database_migration_service.with_raw_response.describe_fleet_advisor_schemas(
    XAmzTargetDescribeFleetAdvisorSchemas.AMAZON_DM_SV20160101_DESCRIBE_FLEET_ADVISOR_SCHEMAS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeFleetAdvisorSchemasErrorBody
```

**Async**

```python
result = await async_client.aws_database_migration_service.with_raw_response.describe_fleet_advisor_schemas(
    XAmzTargetDescribeFleetAdvisorSchemas.AMAZON_DM_SV20160101_DESCRIBE_FLEET_ADVISOR_SCHEMAS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeFleetAdvisorSchemasErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeFleetAdvisorSchemasOrStr](amazon_dms/models/enums/x_amz_target_describe_fleet_advisor_schemas.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dms/core/results.py)&#91;None, [DescribeFleetAdvisorSchemasErrorBody](amazon_dms/errors/describe_fleet_advisor_schemas_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeFleetAdvisorSchemasErrorBody](amazon_dms/errors/describe_fleet_advisor_schemas_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_dms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_orderable_replication_instances(x_amz_target: XAmzTargetDescribeOrderableReplicationInstancesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about the replication instance types that can be created in the specified region.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_database_migration_service.with_raw_response.describe_orderable_replication_instances(
    XAmzTargetDescribeOrderableReplicationInstances.AMAZON_DM_SV20160101_DESCRIBE_ORDERABLE_REPLICATION_INSTANCES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.aws_database_migration_service.with_raw_response.describe_orderable_replication_instances(
    XAmzTargetDescribeOrderableReplicationInstances.AMAZON_DM_SV20160101_DESCRIBE_ORDERABLE_REPLICATION_INSTANCES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeOrderableReplicationInstancesOrStr](amazon_dms/models/enums/x_amz_target_describe_orderable_replication_instances.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dms/core/results.py)&#91;None, [RawError](amazon_dms/core/results.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RawError](amazon_dms/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_pending_maintenance_actions(x_amz_target: XAmzTargetDescribePendingMaintenanceActionsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribePendingMaintenanceActionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of upcoming maintenance events for replication instances in your account in the current Region.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_database_migration_service.with_raw_response.describe_pending_maintenance_actions(
    XAmzTargetDescribePendingMaintenanceActions.AMAZON_DM_SV20160101_DESCRIBE_PENDING_MAINTENANCE_ACTIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribePendingMaintenanceActionsErrorBody
```

**Async**

```python
result = await async_client.aws_database_migration_service.with_raw_response.describe_pending_maintenance_actions(
    XAmzTargetDescribePendingMaintenanceActions.AMAZON_DM_SV20160101_DESCRIBE_PENDING_MAINTENANCE_ACTIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribePendingMaintenanceActionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribePendingMaintenanceActionsOrStr](amazon_dms/models/enums/x_amz_target_describe_pending_maintenance_actions.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dms/core/results.py)&#91;None, [DescribePendingMaintenanceActionsErrorBody](amazon_dms/errors/describe_pending_maintenance_actions_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribePendingMaintenanceActionsErrorBody](amazon_dms/errors/describe_pending_maintenance_actions_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_dms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_recommendation_limitations(x_amz_target: XAmzTargetDescribeRecommendationLimitationsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeRecommendationLimitationsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

End of support notice: On May 20, 2026, Amazon Web Services will end support for Amazon Web Services DMS Fleet Advisor;. After May 20, 2026, you will no longer be able to access the Amazon Web Services DMS Fleet Advisor; console or Amazon Web Services DMS Fleet Advisor; resources. For more information, see Amazon Web Services DMS Fleet Advisor end of support. Returns a paginated list of limitations for recommendations of target Amazon Web Services engines.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_database_migration_service.with_raw_response.describe_recommendation_limitations(
    XAmzTargetDescribeRecommendationLimitations.AMAZON_DM_SV20160101_DESCRIBE_RECOMMENDATION_LIMITATIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeRecommendationLimitationsErrorBody
```

**Async**

```python
result = await async_client.aws_database_migration_service.with_raw_response.describe_recommendation_limitations(
    XAmzTargetDescribeRecommendationLimitations.AMAZON_DM_SV20160101_DESCRIBE_RECOMMENDATION_LIMITATIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeRecommendationLimitationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeRecommendationLimitationsOrStr](amazon_dms/models/enums/x_amz_target_describe_recommendation_limitations.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dms/core/results.py)&#91;None, [DescribeRecommendationLimitationsErrorBody](amazon_dms/errors/describe_recommendation_limitations_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeRecommendationLimitationsErrorBody](amazon_dms/errors/describe_recommendation_limitations_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_dms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_recommendations(x_amz_target: XAmzTargetDescribeRecommendationsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeRecommendationsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

End of support notice: On May 20, 2026, Amazon Web Services will end support for Amazon Web Services DMS Fleet Advisor;. After May 20, 2026, you will no longer be able to access the Amazon Web Services DMS Fleet Advisor; console or Amazon Web Services DMS Fleet Advisor; resources. For more information, see Amazon Web Services DMS Fleet Advisor end of support. Returns a paginated list of target engine recommendations for your source databases.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_database_migration_service.with_raw_response.describe_recommendations(
    XAmzTargetDescribeRecommendations.AMAZON_DM_SV20160101_DESCRIBE_RECOMMENDATIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeRecommendationsErrorBody
```

**Async**

```python
result = await async_client.aws_database_migration_service.with_raw_response.describe_recommendations(
    XAmzTargetDescribeRecommendations.AMAZON_DM_SV20160101_DESCRIBE_RECOMMENDATIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeRecommendationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeRecommendationsOrStr](amazon_dms/models/enums/x_amz_target_describe_recommendations.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dms/core/results.py)&#91;None, [DescribeRecommendationsErrorBody](amazon_dms/errors/describe_recommendations_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeRecommendationsErrorBody](amazon_dms/errors/describe_recommendations_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_dms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_refresh_schemas_status(x_amz_target: XAmzTargetDescribeRefreshSchemasStatusOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeRefreshSchemasStatusErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the status of the RefreshSchemas operation.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_database_migration_service.with_raw_response.describe_refresh_schemas_status(
    XAmzTargetDescribeRefreshSchemasStatus.AMAZON_DM_SV20160101_DESCRIBE_REFRESH_SCHEMAS_STATUS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeRefreshSchemasStatusErrorBody
```

**Async**

```python
result = await async_client.aws_database_migration_service.with_raw_response.describe_refresh_schemas_status(
    XAmzTargetDescribeRefreshSchemasStatus.AMAZON_DM_SV20160101_DESCRIBE_REFRESH_SCHEMAS_STATUS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeRefreshSchemasStatusErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeRefreshSchemasStatusOrStr](amazon_dms/models/enums/x_amz_target_describe_refresh_schemas_status.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dms/core/results.py)&#91;None, [DescribeRefreshSchemasStatusErrorBody](amazon_dms/errors/describe_refresh_schemas_status_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeRefreshSchemasStatusErrorBody](amazon_dms/errors/describe_refresh_schemas_status_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_dms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_replication_instance_task_logs(x_amz_target: XAmzTargetDescribeReplicationInstanceTaskLogsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeReplicationInstanceTaskLogsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about the task logs for the specified task.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_database_migration_service.with_raw_response.describe_replication_instance_task_logs(
    XAmzTargetDescribeReplicationInstanceTaskLogs.AMAZON_DM_SV20160101_DESCRIBE_REPLICATION_INSTANCE_TASK_LOGS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeReplicationInstanceTaskLogsErrorBody
```

**Async**

```python
result = await async_client.aws_database_migration_service.with_raw_response.describe_replication_instance_task_logs(
    XAmzTargetDescribeReplicationInstanceTaskLogs.AMAZON_DM_SV20160101_DESCRIBE_REPLICATION_INSTANCE_TASK_LOGS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeReplicationInstanceTaskLogsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeReplicationInstanceTaskLogsOrStr](amazon_dms/models/enums/x_amz_target_describe_replication_instance_task_logs.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dms/core/results.py)&#91;None, [DescribeReplicationInstanceTaskLogsErrorBody](amazon_dms/errors/describe_replication_instance_task_logs_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeReplicationInstanceTaskLogsErrorBody](amazon_dms/errors/describe_replication_instance_task_logs_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_dms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_replication_instances(x_amz_target: XAmzTargetDescribeReplicationInstancesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeReplicationInstancesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about replication instances for your account in the current region.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_database_migration_service.with_raw_response.describe_replication_instances(
    XAmzTargetDescribeReplicationInstances.AMAZON_DM_SV20160101_DESCRIBE_REPLICATION_INSTANCES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeReplicationInstancesErrorBody
```

**Async**

```python
result = await async_client.aws_database_migration_service.with_raw_response.describe_replication_instances(
    XAmzTargetDescribeReplicationInstances.AMAZON_DM_SV20160101_DESCRIBE_REPLICATION_INSTANCES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeReplicationInstancesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeReplicationInstancesOrStr](amazon_dms/models/enums/x_amz_target_describe_replication_instances.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dms/core/results.py)&#91;None, [DescribeReplicationInstancesErrorBody](amazon_dms/errors/describe_replication_instances_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeReplicationInstancesErrorBody](amazon_dms/errors/describe_replication_instances_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_dms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_replication_subnet_groups(x_amz_target: XAmzTargetDescribeReplicationSubnetGroupsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeReplicationSubnetGroupsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about the replication subnet groups.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_database_migration_service.with_raw_response.describe_replication_subnet_groups(
    XAmzTargetDescribeReplicationSubnetGroups.AMAZON_DM_SV20160101_DESCRIBE_REPLICATION_SUBNET_GROUPS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeReplicationSubnetGroupsErrorBody
```

**Async**

```python
result = await async_client.aws_database_migration_service.with_raw_response.describe_replication_subnet_groups(
    XAmzTargetDescribeReplicationSubnetGroups.AMAZON_DM_SV20160101_DESCRIBE_REPLICATION_SUBNET_GROUPS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeReplicationSubnetGroupsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeReplicationSubnetGroupsOrStr](amazon_dms/models/enums/x_amz_target_describe_replication_subnet_groups.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dms/core/results.py)&#91;None, [DescribeReplicationSubnetGroupsErrorBody](amazon_dms/errors/describe_replication_subnet_groups_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeReplicationSubnetGroupsErrorBody](amazon_dms/errors/describe_replication_subnet_groups_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_dms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_replication_task_assessment_results(x_amz_target: XAmzTargetDescribeReplicationTaskAssessmentResultsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeReplicationTaskAssessmentResultsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the task assessment results from the Amazon S3 bucket that DMS creates in your Amazon Web Services account. This action always returns the latest results. For more information about DMS task assessments, see Creating a task assessment report in the Database Migration Service User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_database_migration_service.with_raw_response.describe_replication_task_assessment_results(
    XAmzTargetDescribeReplicationTaskAssessmentResults.AMAZON_DM_SV20160101_DESCRIBE_REPLICATION_TASK_ASSESSMENT_RESULTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeReplicationTaskAssessmentResultsErrorBody
```

**Async**

```python
result = await async_client.aws_database_migration_service.with_raw_response.describe_replication_task_assessment_results(
    XAmzTargetDescribeReplicationTaskAssessmentResults.AMAZON_DM_SV20160101_DESCRIBE_REPLICATION_TASK_ASSESSMENT_RESULTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeReplicationTaskAssessmentResultsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeReplicationTaskAssessmentResultsOrStr](amazon_dms/models/enums/x_amz_target_describe_replication_task_assessment_results.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dms/core/results.py)&#91;None, [DescribeReplicationTaskAssessmentResultsErrorBody](amazon_dms/errors/describe_replication_task_assessment_results_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeReplicationTaskAssessmentResultsErrorBody](amazon_dms/errors/describe_replication_task_assessment_results_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_dms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_replication_task_assessment_runs(x_amz_target: XAmzTargetDescribeReplicationTaskAssessmentRunsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeReplicationTaskAssessmentRunsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a paginated list of premigration assessment runs based on filter settings. These filter settings can specify a combination of premigration assessment runs, migration tasks, replication instances, and assessment run status values. This operation doesn't return information about individual assessments. For this information, see the DescribeReplicationTaskIndividualAssessments operation.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_database_migration_service.with_raw_response.describe_replication_task_assessment_runs(
    XAmzTargetDescribeReplicationTaskAssessmentRuns.AMAZON_DM_SV20160101_DESCRIBE_REPLICATION_TASK_ASSESSMENT_RUNS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeReplicationTaskAssessmentRunsErrorBody
```

**Async**

```python
result = await async_client.aws_database_migration_service.with_raw_response.describe_replication_task_assessment_runs(
    XAmzTargetDescribeReplicationTaskAssessmentRuns.AMAZON_DM_SV20160101_DESCRIBE_REPLICATION_TASK_ASSESSMENT_RUNS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeReplicationTaskAssessmentRunsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeReplicationTaskAssessmentRunsOrStr](amazon_dms/models/enums/x_amz_target_describe_replication_task_assessment_runs.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dms/core/results.py)&#91;None, [DescribeReplicationTaskAssessmentRunsErrorBody](amazon_dms/errors/describe_replication_task_assessment_runs_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeReplicationTaskAssessmentRunsErrorBody](amazon_dms/errors/describe_replication_task_assessment_runs_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_dms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_replication_task_individual_assessments(x_amz_target: XAmzTargetDescribeReplicationTaskIndividualAssessmentsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeReplicationTaskIndividualAssessmentsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a paginated list of individual assessments based on filter settings. These filter settings can specify a combination of premigration assessment runs, migration tasks, and assessment status values.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_database_migration_service.with_raw_response.describe_replication_task_individual_assessments(
    XAmzTargetDescribeReplicationTaskIndividualAssessments.AMAZON_DM_SV20160101_DESCRIBE_REPLICATION_TASK_INDIVIDUAL_ASSESSMENTS,
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeReplicationTaskIndividualAssessmentsErrorBody
```

**Async**

```python
result = await async_client.aws_database_migration_service.with_raw_response.describe_replication_task_individual_assessments(
    XAmzTargetDescribeReplicationTaskIndividualAssessments.AMAZON_DM_SV20160101_DESCRIBE_REPLICATION_TASK_INDIVIDUAL_ASSESSMENTS,
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeReplicationTaskIndividualAssessmentsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeReplicationTaskIndividualAssessmentsOrStr](amazon_dms/models/enums/x_amz_target_describe_replication_task_individual_assessments.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dms/core/results.py)&#91;None, [DescribeReplicationTaskIndividualAssessmentsErrorBody](amazon_dms/errors/describe_replication_task_individual_assessments_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeReplicationTaskIndividualAssessmentsErrorBody](amazon_dms/errors/describe_replication_task_individual_assessments_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_dms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_replication_tasks(x_amz_target: XAmzTargetDescribeReplicationTasksOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeReplicationTasksErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about replication tasks for your account in the current region.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_database_migration_service.with_raw_response.describe_replication_tasks(
    XAmzTargetDescribeReplicationTasks.AMAZON_DM_SV20160101_DESCRIBE_REPLICATION_TASKS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeReplicationTasksErrorBody
```

**Async**

```python
result = await async_client.aws_database_migration_service.with_raw_response.describe_replication_tasks(
    XAmzTargetDescribeReplicationTasks.AMAZON_DM_SV20160101_DESCRIBE_REPLICATION_TASKS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeReplicationTasksErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeReplicationTasksOrStr](amazon_dms/models/enums/x_amz_target_describe_replication_tasks.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dms/core/results.py)&#91;None, [DescribeReplicationTasksErrorBody](amazon_dms/errors/describe_replication_tasks_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeReplicationTasksErrorBody](amazon_dms/errors/describe_replication_tasks_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_dms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_schemas(x_amz_target: XAmzTargetDescribeSchemasOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeSchemasErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about the schema for the specified endpoint.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_database_migration_service.with_raw_response.describe_schemas(
    XAmzTargetDescribeSchemas.AMAZON_DM_SV20160101_DESCRIBE_SCHEMAS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeSchemasErrorBody
```

**Async**

```python
result = await async_client.aws_database_migration_service.with_raw_response.describe_schemas(
    XAmzTargetDescribeSchemas.AMAZON_DM_SV20160101_DESCRIBE_SCHEMAS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeSchemasErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeSchemasOrStr](amazon_dms/models/enums/x_amz_target_describe_schemas.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dms/core/results.py)&#91;None, [DescribeSchemasErrorBody](amazon_dms/errors/describe_schemas_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeSchemasErrorBody](amazon_dms/errors/describe_schemas_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_dms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_table_statistics(x_amz_target: XAmzTargetDescribeTableStatisticsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeTableStatisticsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns table statistics on the database migration task, including table name, rows inserted, rows updated, and rows deleted. Note that the "last updated" column the DMS console only indicates the time that DMS last updated the table statistics record for a table. It does not indicate the time of the last update to the table.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_database_migration_service.with_raw_response.describe_table_statistics(
    XAmzTargetDescribeTableStatistics.AMAZON_DM_SV20160101_DESCRIBE_TABLE_STATISTICS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeTableStatisticsErrorBody
```

**Async**

```python
result = await async_client.aws_database_migration_service.with_raw_response.describe_table_statistics(
    XAmzTargetDescribeTableStatistics.AMAZON_DM_SV20160101_DESCRIBE_TABLE_STATISTICS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeTableStatisticsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeTableStatisticsOrStr](amazon_dms/models/enums/x_amz_target_describe_table_statistics.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dms/core/results.py)&#91;None, [DescribeTableStatisticsErrorBody](amazon_dms/errors/describe_table_statistics_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeTableStatisticsErrorBody](amazon_dms/errors/describe_table_statistics_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_dms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def import_certificate(x_amz_target: XAmzTargetImportCertificateOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ImportCertificateErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Uploads the specified certificate.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_database_migration_service.with_raw_response.import_certificate(
    XAmzTargetImportCertificate.AMAZON_DM_SV20160101_IMPORT_CERTIFICATE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ImportCertificateErrorBody
```

**Async**

```python
result = await async_client.aws_database_migration_service.with_raw_response.import_certificate(
    XAmzTargetImportCertificate.AMAZON_DM_SV20160101_IMPORT_CERTIFICATE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ImportCertificateErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetImportCertificateOrStr](amazon_dms/models/enums/x_amz_target_import_certificate.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dms/core/results.py)&#91;None, [ImportCertificateErrorBody](amazon_dms/errors/import_certificate_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ImportCertificateErrorBody](amazon_dms/errors/import_certificate_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_dms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_tags_for_resource(x_amz_target: XAmzTargetListTagsForResourceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListTagsForResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists all metadata tags attached to an DMS resource, including replication instance, endpoint, subnet group, and migration task. For more information, see Tag data type description.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_database_migration_service.with_raw_response.list_tags_for_resource(
    XAmzTargetListTagsForResource.AMAZON_DM_SV20160101_LIST_TAGS_FOR_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTagsForResourceErrorBody
```

**Async**

```python
result = await async_client.aws_database_migration_service.with_raw_response.list_tags_for_resource(
    XAmzTargetListTagsForResource.AMAZON_DM_SV20160101_LIST_TAGS_FOR_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTagsForResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListTagsForResourceOrStr](amazon_dms/models/enums/x_amz_target_list_tags_for_resource.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dms/core/results.py)&#91;None, [ListTagsForResourceErrorBody](amazon_dms/errors/list_tags_for_resource_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListTagsForResourceErrorBody](amazon_dms/errors/list_tags_for_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_dms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def modify_endpoint(x_amz_target: XAmzTargetModifyEndpointOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ModifyEndpointErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Modifies the specified endpoint. For a MySQL source or target endpoint, don't explicitly specify the database using the DatabaseName request parameter on the ModifyEndpoint API call. Specifying DatabaseName when you modify a MySQL endpoint replicates all the task tables to this single database. For MySQL endpoints, you specify the database only when you specify the schema in the table-mapping rules of the DMS task.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_database_migration_service.with_raw_response.modify_endpoint(
    XAmzTargetModifyEndpoint.AMAZON_DM_SV20160101_MODIFY_ENDPOINT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ModifyEndpointErrorBody
```

**Async**

```python
result = await async_client.aws_database_migration_service.with_raw_response.modify_endpoint(
    XAmzTargetModifyEndpoint.AMAZON_DM_SV20160101_MODIFY_ENDPOINT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ModifyEndpointErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetModifyEndpointOrStr](amazon_dms/models/enums/x_amz_target_modify_endpoint.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dms/core/results.py)&#91;None, [ModifyEndpointErrorBody](amazon_dms/errors/modify_endpoint_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ModifyEndpointErrorBody](amazon_dms/errors/modify_endpoint_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_dms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def modify_event_subscription(x_amz_target: XAmzTargetModifyEventSubscriptionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ModifyEventSubscriptionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Modifies an existing DMS event notification subscription.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_database_migration_service.with_raw_response.modify_event_subscription(
    XAmzTargetModifyEventSubscription.AMAZON_DM_SV20160101_MODIFY_EVENT_SUBSCRIPTION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ModifyEventSubscriptionErrorBody
```

**Async**

```python
result = await async_client.aws_database_migration_service.with_raw_response.modify_event_subscription(
    XAmzTargetModifyEventSubscription.AMAZON_DM_SV20160101_MODIFY_EVENT_SUBSCRIPTION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ModifyEventSubscriptionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetModifyEventSubscriptionOrStr](amazon_dms/models/enums/x_amz_target_modify_event_subscription.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dms/core/results.py)&#91;None, [ModifyEventSubscriptionErrorBody](amazon_dms/errors/modify_event_subscription_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ModifyEventSubscriptionErrorBody](amazon_dms/errors/modify_event_subscription_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_dms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def modify_replication_instance(x_amz_target: XAmzTargetModifyReplicationInstanceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ModifyReplicationInstanceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Modifies the replication instance to apply new settings. You can change one or more parameters by specifying these parameters and the new values in the request. Some settings are applied during the maintenance window.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_database_migration_service.with_raw_response.modify_replication_instance(
    XAmzTargetModifyReplicationInstance.AMAZON_DM_SV20160101_MODIFY_REPLICATION_INSTANCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ModifyReplicationInstanceErrorBody
```

**Async**

```python
result = await async_client.aws_database_migration_service.with_raw_response.modify_replication_instance(
    XAmzTargetModifyReplicationInstance.AMAZON_DM_SV20160101_MODIFY_REPLICATION_INSTANCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ModifyReplicationInstanceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetModifyReplicationInstanceOrStr](amazon_dms/models/enums/x_amz_target_modify_replication_instance.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dms/core/results.py)&#91;None, [ModifyReplicationInstanceErrorBody](amazon_dms/errors/modify_replication_instance_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ModifyReplicationInstanceErrorBody](amazon_dms/errors/modify_replication_instance_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_dms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def modify_replication_subnet_group(x_amz_target: XAmzTargetModifyReplicationSubnetGroupOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ModifyReplicationSubnetGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Modifies the settings for the specified replication subnet group.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_database_migration_service.with_raw_response.modify_replication_subnet_group(
    XAmzTargetModifyReplicationSubnetGroup.AMAZON_DM_SV20160101_MODIFY_REPLICATION_SUBNET_GROUP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ModifyReplicationSubnetGroupErrorBody
```

**Async**

```python
result = await async_client.aws_database_migration_service.with_raw_response.modify_replication_subnet_group(
    XAmzTargetModifyReplicationSubnetGroup.AMAZON_DM_SV20160101_MODIFY_REPLICATION_SUBNET_GROUP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ModifyReplicationSubnetGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetModifyReplicationSubnetGroupOrStr](amazon_dms/models/enums/x_amz_target_modify_replication_subnet_group.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dms/core/results.py)&#91;None, [ModifyReplicationSubnetGroupErrorBody](amazon_dms/errors/modify_replication_subnet_group_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ModifyReplicationSubnetGroupErrorBody](amazon_dms/errors/modify_replication_subnet_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_dms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def modify_replication_task(x_amz_target: XAmzTargetModifyReplicationTaskOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ModifyReplicationTaskErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Modifies the specified replication task. You can't modify the task endpoints. The task must be stopped before you can modify it. For more information about DMS tasks, see Working with Migration Tasks in the Database Migration Service User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_database_migration_service.with_raw_response.modify_replication_task(
    XAmzTargetModifyReplicationTask.AMAZON_DM_SV20160101_MODIFY_REPLICATION_TASK
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ModifyReplicationTaskErrorBody
```

**Async**

```python
result = await async_client.aws_database_migration_service.with_raw_response.modify_replication_task(
    XAmzTargetModifyReplicationTask.AMAZON_DM_SV20160101_MODIFY_REPLICATION_TASK
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ModifyReplicationTaskErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetModifyReplicationTaskOrStr](amazon_dms/models/enums/x_amz_target_modify_replication_task.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dms/core/results.py)&#91;None, [ModifyReplicationTaskErrorBody](amazon_dms/errors/modify_replication_task_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ModifyReplicationTaskErrorBody](amazon_dms/errors/modify_replication_task_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_dms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def move_replication_task(x_amz_target: XAmzTargetMoveReplicationTaskOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, MoveReplicationTaskErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Moves a replication task from its current replication instance to a different target replication instance using the specified parameters. The target replication instance must be created with the same or later DMS version as the current replication instance.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_database_migration_service.with_raw_response.move_replication_task(
    XAmzTargetMoveReplicationTask.AMAZON_DM_SV20160101_MOVE_REPLICATION_TASK
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type MoveReplicationTaskErrorBody
```

**Async**

```python
result = await async_client.aws_database_migration_service.with_raw_response.move_replication_task(
    XAmzTargetMoveReplicationTask.AMAZON_DM_SV20160101_MOVE_REPLICATION_TASK
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type MoveReplicationTaskErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetMoveReplicationTaskOrStr](amazon_dms/models/enums/x_amz_target_move_replication_task.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dms/core/results.py)&#91;None, [MoveReplicationTaskErrorBody](amazon_dms/errors/move_replication_task_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[MoveReplicationTaskErrorBody](amazon_dms/errors/move_replication_task_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_dms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def reboot_replication_instance(x_amz_target: XAmzTargetRebootReplicationInstanceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RebootReplicationInstanceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Reboots a replication instance. Rebooting results in a momentary outage, until the replication instance becomes available again.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_database_migration_service.with_raw_response.reboot_replication_instance(
    XAmzTargetRebootReplicationInstance.AMAZON_DM_SV20160101_REBOOT_REPLICATION_INSTANCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RebootReplicationInstanceErrorBody
```

**Async**

```python
result = await async_client.aws_database_migration_service.with_raw_response.reboot_replication_instance(
    XAmzTargetRebootReplicationInstance.AMAZON_DM_SV20160101_REBOOT_REPLICATION_INSTANCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RebootReplicationInstanceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetRebootReplicationInstanceOrStr](amazon_dms/models/enums/x_amz_target_reboot_replication_instance.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dms/core/results.py)&#91;None, [RebootReplicationInstanceErrorBody](amazon_dms/errors/reboot_replication_instance_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RebootReplicationInstanceErrorBody](amazon_dms/errors/reboot_replication_instance_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_dms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def refresh_schemas(x_amz_target: XAmzTargetRefreshSchemasOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RefreshSchemasErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Populates the schema for the specified endpoint. This is an asynchronous operation and can take several minutes. You can check the status of this operation by calling the DescribeRefreshSchemasStatus operation.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_database_migration_service.with_raw_response.refresh_schemas(
    XAmzTargetRefreshSchemas.AMAZON_DM_SV20160101_REFRESH_SCHEMAS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RefreshSchemasErrorBody
```

**Async**

```python
result = await async_client.aws_database_migration_service.with_raw_response.refresh_schemas(
    XAmzTargetRefreshSchemas.AMAZON_DM_SV20160101_REFRESH_SCHEMAS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RefreshSchemasErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetRefreshSchemasOrStr](amazon_dms/models/enums/x_amz_target_refresh_schemas.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dms/core/results.py)&#91;None, [RefreshSchemasErrorBody](amazon_dms/errors/refresh_schemas_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RefreshSchemasErrorBody](amazon_dms/errors/refresh_schemas_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_dms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def reload_tables(x_amz_target: XAmzTargetReloadTablesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ReloadTablesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Reloads the target database table with the source data. You can only use this operation with a task in the RUNNING state, otherwise the service will throw an InvalidResourceStateFault exception.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_database_migration_service.with_raw_response.reload_tables(
    XAmzTargetReloadTables.AMAZON_DM_SV20160101_RELOAD_TABLES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ReloadTablesErrorBody
```

**Async**

```python
result = await async_client.aws_database_migration_service.with_raw_response.reload_tables(
    XAmzTargetReloadTables.AMAZON_DM_SV20160101_RELOAD_TABLES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ReloadTablesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetReloadTablesOrStr](amazon_dms/models/enums/x_amz_target_reload_tables.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dms/core/results.py)&#91;None, [ReloadTablesErrorBody](amazon_dms/errors/reload_tables_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ReloadTablesErrorBody](amazon_dms/errors/reload_tables_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_dms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def remove_tags_from_resource(x_amz_target: XAmzTargetRemoveTagsFromResourceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RemoveTagsFromResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes metadata tags from an DMS resource, including replication instance, endpoint, subnet group, and migration task. For more information, see Tag data type description.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_database_migration_service.with_raw_response.remove_tags_from_resource(
    XAmzTargetRemoveTagsFromResource.AMAZON_DM_SV20160101_REMOVE_TAGS_FROM_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RemoveTagsFromResourceErrorBody
```

**Async**

```python
result = await async_client.aws_database_migration_service.with_raw_response.remove_tags_from_resource(
    XAmzTargetRemoveTagsFromResource.AMAZON_DM_SV20160101_REMOVE_TAGS_FROM_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RemoveTagsFromResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetRemoveTagsFromResourceOrStr](amazon_dms/models/enums/x_amz_target_remove_tags_from_resource.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dms/core/results.py)&#91;None, [RemoveTagsFromResourceErrorBody](amazon_dms/errors/remove_tags_from_resource_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RemoveTagsFromResourceErrorBody](amazon_dms/errors/remove_tags_from_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_dms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def run_fleet_advisor_lsa_analysis(x_amz_target: XAmzTargetRunFleetAdvisorLsaAnalysisOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RunFleetAdvisorLsaAnalysisErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

End of support notice: On May 20, 2026, Amazon Web Services will end support for Amazon Web Services DMS Fleet Advisor;. After May 20, 2026, you will no longer be able to access the Amazon Web Services DMS Fleet Advisor; console or Amazon Web Services DMS Fleet Advisor; resources. For more information, see Amazon Web Services DMS Fleet Advisor end of support. Runs large-scale assessment (LSA) analysis on every Fleet Advisor collector in your account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_database_migration_service.with_raw_response.run_fleet_advisor_lsa_analysis(
    XAmzTargetRunFleetAdvisorLsaAnalysis.AMAZON_DM_SV20160101_RUN_FLEET_ADVISOR_LSA_ANALYSIS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RunFleetAdvisorLsaAnalysisErrorBody
```

**Async**

```python
result = await async_client.aws_database_migration_service.with_raw_response.run_fleet_advisor_lsa_analysis(
    XAmzTargetRunFleetAdvisorLsaAnalysis.AMAZON_DM_SV20160101_RUN_FLEET_ADVISOR_LSA_ANALYSIS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RunFleetAdvisorLsaAnalysisErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetRunFleetAdvisorLsaAnalysisOrStr](amazon_dms/models/enums/x_amz_target_run_fleet_advisor_lsa_analysis.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dms/core/results.py)&#91;None, [RunFleetAdvisorLsaAnalysisErrorBody](amazon_dms/errors/run_fleet_advisor_lsa_analysis_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RunFleetAdvisorLsaAnalysisErrorBody](amazon_dms/errors/run_fleet_advisor_lsa_analysis_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_dms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_recommendations(x_amz_target: XAmzTargetStartRecommendationsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, StartRecommendationsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

End of support notice: On May 20, 2026, Amazon Web Services will end support for Amazon Web Services DMS Fleet Advisor;. After May 20, 2026, you will no longer be able to access the Amazon Web Services DMS Fleet Advisor; console or Amazon Web Services DMS Fleet Advisor; resources. For more information, see Amazon Web Services DMS Fleet Advisor end of support. Starts the analysis of your source database to provide recommendations of target engines. You can create recommendations for multiple source databases using BatchStartRecommendations.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_database_migration_service.with_raw_response.start_recommendations(
    XAmzTargetStartRecommendations.AMAZON_DM_SV20160101_START_RECOMMENDATIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartRecommendationsErrorBody
```

**Async**

```python
result = await async_client.aws_database_migration_service.with_raw_response.start_recommendations(
    XAmzTargetStartRecommendations.AMAZON_DM_SV20160101_START_RECOMMENDATIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartRecommendationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetStartRecommendationsOrStr](amazon_dms/models/enums/x_amz_target_start_recommendations.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dms/core/results.py)&#91;None, [StartRecommendationsErrorBody](amazon_dms/errors/start_recommendations_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[StartRecommendationsErrorBody](amazon_dms/errors/start_recommendations_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_dms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_replication_task(x_amz_target: XAmzTargetStartReplicationTaskOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, StartReplicationTaskErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Starts the replication task. For more information about DMS tasks, see Working with Migration Tasks in the Database Migration Service User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_database_migration_service.with_raw_response.start_replication_task(
    XAmzTargetStartReplicationTask.AMAZON_DM_SV20160101_START_REPLICATION_TASK
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartReplicationTaskErrorBody
```

**Async**

```python
result = await async_client.aws_database_migration_service.with_raw_response.start_replication_task(
    XAmzTargetStartReplicationTask.AMAZON_DM_SV20160101_START_REPLICATION_TASK
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartReplicationTaskErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetStartReplicationTaskOrStr](amazon_dms/models/enums/x_amz_target_start_replication_task.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dms/core/results.py)&#91;None, [StartReplicationTaskErrorBody](amazon_dms/errors/start_replication_task_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[StartReplicationTaskErrorBody](amazon_dms/errors/start_replication_task_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_dms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_replication_task_assessment(x_amz_target: XAmzTargetStartReplicationTaskAssessmentOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, StartReplicationTaskAssessmentErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Starts the replication task assessment for unsupported data types in the source database. You can only use this operation for a task if the following conditions are true: The task must be in the stopped state. The task must have successful connections to the source and target. If either of these conditions are not met, an InvalidResourceStateFault error will result. For information about DMS task assessments, see Creating a task assessment report in the Database Migration Service User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_database_migration_service.with_raw_response.start_replication_task_assessment(
    XAmzTargetStartReplicationTaskAssessment.AMAZON_DM_SV20160101_START_REPLICATION_TASK_ASSESSMENT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartReplicationTaskAssessmentErrorBody
```

**Async**

```python
result = await async_client.aws_database_migration_service.with_raw_response.start_replication_task_assessment(
    XAmzTargetStartReplicationTaskAssessment.AMAZON_DM_SV20160101_START_REPLICATION_TASK_ASSESSMENT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartReplicationTaskAssessmentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetStartReplicationTaskAssessmentOrStr](amazon_dms/models/enums/x_amz_target_start_replication_task_assessment.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dms/core/results.py)&#91;None, [StartReplicationTaskAssessmentErrorBody](amazon_dms/errors/start_replication_task_assessment_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[StartReplicationTaskAssessmentErrorBody](amazon_dms/errors/start_replication_task_assessment_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_dms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_replication_task_assessment_run(x_amz_target: XAmzTargetStartReplicationTaskAssessmentRunOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, StartReplicationTaskAssessmentRunErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Starts a new premigration assessment run for one or more individual assessments of a migration task. The assessments that you can specify depend on the source and target database engine and the migration type defined for the given task. To run this operation, your migration task must already be created. After you run this operation, you can review the status of each individual assessment. You can also run the migration task manually after the assessment run and its individual assessments complete.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_database_migration_service.with_raw_response.start_replication_task_assessment_run(
    XAmzTargetStartReplicationTaskAssessmentRun.AMAZON_DM_SV20160101_START_REPLICATION_TASK_ASSESSMENT_RUN
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartReplicationTaskAssessmentRunErrorBody
```

**Async**

```python
result = await async_client.aws_database_migration_service.with_raw_response.start_replication_task_assessment_run(
    XAmzTargetStartReplicationTaskAssessmentRun.AMAZON_DM_SV20160101_START_REPLICATION_TASK_ASSESSMENT_RUN
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartReplicationTaskAssessmentRunErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetStartReplicationTaskAssessmentRunOrStr](amazon_dms/models/enums/x_amz_target_start_replication_task_assessment_run.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dms/core/results.py)&#91;None, [StartReplicationTaskAssessmentRunErrorBody](amazon_dms/errors/start_replication_task_assessment_run_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[StartReplicationTaskAssessmentRunErrorBody](amazon_dms/errors/start_replication_task_assessment_run_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_dms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def stop_replication_task(x_amz_target: XAmzTargetStopReplicationTaskOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, StopReplicationTaskErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Stops the replication task.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_database_migration_service.with_raw_response.stop_replication_task(
    XAmzTargetStopReplicationTask.AMAZON_DM_SV20160101_STOP_REPLICATION_TASK
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StopReplicationTaskErrorBody
```

**Async**

```python
result = await async_client.aws_database_migration_service.with_raw_response.stop_replication_task(
    XAmzTargetStopReplicationTask.AMAZON_DM_SV20160101_STOP_REPLICATION_TASK
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StopReplicationTaskErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetStopReplicationTaskOrStr](amazon_dms/models/enums/x_amz_target_stop_replication_task.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dms/core/results.py)&#91;None, [StopReplicationTaskErrorBody](amazon_dms/errors/stop_replication_task_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[StopReplicationTaskErrorBody](amazon_dms/errors/stop_replication_task_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_dms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def test_connection(x_amz_target: XAmzTargetTestConnectionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, TestConnectionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Tests the connection between the replication instance and the endpoint.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_database_migration_service.with_raw_response.test_connection(
    XAmzTargetTestConnection.AMAZON_DM_SV20160101_TEST_CONNECTION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TestConnectionErrorBody
```

**Async**

```python
result = await async_client.aws_database_migration_service.with_raw_response.test_connection(
    XAmzTargetTestConnection.AMAZON_DM_SV20160101_TEST_CONNECTION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TestConnectionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetTestConnectionOrStr](amazon_dms/models/enums/x_amz_target_test_connection.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dms/core/results.py)&#91;None, [TestConnectionErrorBody](amazon_dms/errors/test_connection_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[TestConnectionErrorBody](amazon_dms/errors/test_connection_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_dms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_subscriptions_to_event_bridge(x_amz_target: XAmzTargetUpdateSubscriptionsToEventBridgeOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateSubscriptionsToEventBridgeErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Migrates 10 active and enabled Amazon SNS subscriptions at a time and converts them to corresponding Amazon EventBridge rules. By default, this operation migrates subscriptions only when all your replication instance versions are 3.4.5 or higher. If any replication instances are from versions earlier than 3.4.5, the operation raises an error and tells you to upgrade these instances to version 3.4.5 or higher. To enable migration regardless of version, set the Force option to true. However, if you don't upgrade instances earlier than version 3.4.5, some types of events might not be available when you use Amazon EventBridge. To call this operation, make sure that you have certain permissions added to your user account. For more information, see Migrating event subscriptions to Amazon EventBridge in the Amazon Web Services Database Migration Service User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_database_migration_service.with_raw_response.update_subscriptions_to_event_bridge(
    XAmzTargetUpdateSubscriptionsToEventBridge.AMAZON_DM_SV20160101_UPDATE_SUBSCRIPTIONS_TO_EVENT_BRIDGE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateSubscriptionsToEventBridgeErrorBody
```

**Async**

```python
result = await async_client.aws_database_migration_service.with_raw_response.update_subscriptions_to_event_bridge(
    XAmzTargetUpdateSubscriptionsToEventBridge.AMAZON_DM_SV20160101_UPDATE_SUBSCRIPTIONS_TO_EVENT_BRIDGE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateSubscriptionsToEventBridgeErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateSubscriptionsToEventBridgeOrStr](amazon_dms/models/enums/x_amz_target_update_subscriptions_to_event_bridge.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dms/core/results.py)&#91;None, [UpdateSubscriptionsToEventBridgeErrorBody](amazon_dms/errors/update_subscriptions_to_event_bridge_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateSubscriptionsToEventBridgeErrorBody](amazon_dms/errors/update_subscriptions_to_event_bridge_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_dms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## DataMigrationApi

> Source: [DataMigrationApi](amazon_dms/apis/data_migration_api.py)

<details>
<summary><code>def create_data_migration(x_amz_target: XAmzTargetAwsDatabaseMigrationServiceDataMigrationApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateDataMigrationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a data migration using the provided settings.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.data_migration_api.with_raw_response.create_data_migration(
    XAmzTargetAwsDatabaseMigrationServiceDataMigrationApi.AMAZON_DM_SV20160101_CREATE_DATA_MIGRATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateDataMigrationErrorBody
```

**Async**

```python
result = await async_client.data_migration_api.with_raw_response.create_data_migration(
    XAmzTargetAwsDatabaseMigrationServiceDataMigrationApi.AMAZON_DM_SV20160101_CREATE_DATA_MIGRATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateDataMigrationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsDatabaseMigrationServiceDataMigrationApiOrStr](amazon_dms/models/enums/x_amz_target_aws_database_migration_service_data_migration_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dms/core/results.py)&#91;None, [CreateDataMigrationErrorBody](amazon_dms/errors/create_data_migration_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateDataMigrationErrorBody](amazon_dms/errors/create_data_migration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_dms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_data_migration(x_amz_target: XAmzTargetDeleteDataMigrationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteDataMigrationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the specified data migration.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.data_migration_api.with_raw_response.delete_data_migration(
    XAmzTargetDeleteDataMigration.AMAZON_DM_SV20160101_DELETE_DATA_MIGRATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteDataMigrationErrorBody
```

**Async**

```python
result = await async_client.data_migration_api.with_raw_response.delete_data_migration(
    XAmzTargetDeleteDataMigration.AMAZON_DM_SV20160101_DELETE_DATA_MIGRATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteDataMigrationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteDataMigrationOrStr](amazon_dms/models/enums/x_amz_target_delete_data_migration.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dms/core/results.py)&#91;None, [DeleteDataMigrationErrorBody](amazon_dms/errors/delete_data_migration_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteDataMigrationErrorBody](amazon_dms/errors/delete_data_migration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_dms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_data_migrations(x_amz_target: XAmzTargetDescribeDataMigrationsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeDataMigrationsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about data migrations.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.data_migration_api.with_raw_response.describe_data_migrations(
    XAmzTargetDescribeDataMigrations.AMAZON_DM_SV20160101_DESCRIBE_DATA_MIGRATIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeDataMigrationsErrorBody
```

**Async**

```python
result = await async_client.data_migration_api.with_raw_response.describe_data_migrations(
    XAmzTargetDescribeDataMigrations.AMAZON_DM_SV20160101_DESCRIBE_DATA_MIGRATIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeDataMigrationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeDataMigrationsOrStr](amazon_dms/models/enums/x_amz_target_describe_data_migrations.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dms/core/results.py)&#91;None, [DescribeDataMigrationsErrorBody](amazon_dms/errors/describe_data_migrations_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeDataMigrationsErrorBody](amazon_dms/errors/describe_data_migrations_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_dms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def modify_data_migration(x_amz_target: XAmzTargetModifyDataMigrationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ModifyDataMigrationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Modifies an existing DMS data migration.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.data_migration_api.with_raw_response.modify_data_migration(
    XAmzTargetModifyDataMigration.AMAZON_DM_SV20160101_MODIFY_DATA_MIGRATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ModifyDataMigrationErrorBody
```

**Async**

```python
result = await async_client.data_migration_api.with_raw_response.modify_data_migration(
    XAmzTargetModifyDataMigration.AMAZON_DM_SV20160101_MODIFY_DATA_MIGRATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ModifyDataMigrationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetModifyDataMigrationOrStr](amazon_dms/models/enums/x_amz_target_modify_data_migration.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dms/core/results.py)&#91;None, [ModifyDataMigrationErrorBody](amazon_dms/errors/modify_data_migration_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ModifyDataMigrationErrorBody](amazon_dms/errors/modify_data_migration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_dms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_data_migration(x_amz_target: XAmzTargetStartDataMigrationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, StartDataMigrationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Starts the specified data migration.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.data_migration_api.with_raw_response.start_data_migration(
    XAmzTargetStartDataMigration.AMAZON_DM_SV20160101_START_DATA_MIGRATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartDataMigrationErrorBody
```

**Async**

```python
result = await async_client.data_migration_api.with_raw_response.start_data_migration(
    XAmzTargetStartDataMigration.AMAZON_DM_SV20160101_START_DATA_MIGRATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartDataMigrationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetStartDataMigrationOrStr](amazon_dms/models/enums/x_amz_target_start_data_migration.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dms/core/results.py)&#91;None, [StartDataMigrationErrorBody](amazon_dms/errors/start_data_migration_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[StartDataMigrationErrorBody](amazon_dms/errors/start_data_migration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_dms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def stop_data_migration(x_amz_target: XAmzTargetStopDataMigrationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, StopDataMigrationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Stops the specified data migration.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.data_migration_api.with_raw_response.stop_data_migration(
    XAmzTargetStopDataMigration.AMAZON_DM_SV20160101_STOP_DATA_MIGRATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StopDataMigrationErrorBody
```

**Async**

```python
result = await async_client.data_migration_api.with_raw_response.stop_data_migration(
    XAmzTargetStopDataMigration.AMAZON_DM_SV20160101_STOP_DATA_MIGRATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StopDataMigrationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetStopDataMigrationOrStr](amazon_dms/models/enums/x_amz_target_stop_data_migration.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dms/core/results.py)&#91;None, [StopDataMigrationErrorBody](amazon_dms/errors/stop_data_migration_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[StopDataMigrationErrorBody](amazon_dms/errors/stop_data_migration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_dms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## DataProviderApi

> Source: [DataProviderApi](amazon_dms/apis/data_provider_api.py)

<details>
<summary><code>def create_data_provider(x_amz_target: XAmzTargetAwsDatabaseMigrationServiceDataProviderApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateDataProviderErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a data provider using the provided settings. A data provider stores a data store type and location information about your database. Required permissions: dms:CreateDataProvider. For more information, see Actions, resources, and condition keys for Database Migration Service.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.data_provider_api.with_raw_response.create_data_provider(
    XAmzTargetAwsDatabaseMigrationServiceDataProviderApi.AMAZON_DM_SV20160101_CREATE_DATA_PROVIDER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateDataProviderErrorBody
```

**Async**

```python
result = await async_client.data_provider_api.with_raw_response.create_data_provider(
    XAmzTargetAwsDatabaseMigrationServiceDataProviderApi.AMAZON_DM_SV20160101_CREATE_DATA_PROVIDER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateDataProviderErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsDatabaseMigrationServiceDataProviderApiOrStr](amazon_dms/models/enums/x_amz_target_aws_database_migration_service_data_provider_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dms/core/results.py)&#91;None, [CreateDataProviderErrorBody](amazon_dms/errors/create_data_provider_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateDataProviderErrorBody](amazon_dms/errors/create_data_provider_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_dms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_data_provider(x_amz_target: XAmzTargetDeleteDataProviderOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteDataProviderErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the specified data provider. Required permissions: dms:DeleteDataProvider. For more information, see Actions, resources, and condition keys for Database Migration Service. All migration projects associated with the data provider must be deleted or modified before you can delete the data provider.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.data_provider_api.with_raw_response.delete_data_provider(
    XAmzTargetDeleteDataProvider.AMAZON_DM_SV20160101_DELETE_DATA_PROVIDER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteDataProviderErrorBody
```

**Async**

```python
result = await async_client.data_provider_api.with_raw_response.delete_data_provider(
    XAmzTargetDeleteDataProvider.AMAZON_DM_SV20160101_DELETE_DATA_PROVIDER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteDataProviderErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteDataProviderOrStr](amazon_dms/models/enums/x_amz_target_delete_data_provider.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dms/core/results.py)&#91;None, [DeleteDataProviderErrorBody](amazon_dms/errors/delete_data_provider_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteDataProviderErrorBody](amazon_dms/errors/delete_data_provider_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_dms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_data_providers(x_amz_target: XAmzTargetDescribeDataProvidersOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeDataProvidersErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a paginated list of data providers for your account in the current region. Required permissions: dms:ListDataProviders. For more information, see Actions, resources, and condition keys for Database Migration Service.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.data_provider_api.with_raw_response.describe_data_providers(
    XAmzTargetDescribeDataProviders.AMAZON_DM_SV20160101_DESCRIBE_DATA_PROVIDERS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeDataProvidersErrorBody
```

**Async**

```python
result = await async_client.data_provider_api.with_raw_response.describe_data_providers(
    XAmzTargetDescribeDataProviders.AMAZON_DM_SV20160101_DESCRIBE_DATA_PROVIDERS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeDataProvidersErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeDataProvidersOrStr](amazon_dms/models/enums/x_amz_target_describe_data_providers.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dms/core/results.py)&#91;None, [DescribeDataProvidersErrorBody](amazon_dms/errors/describe_data_providers_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeDataProvidersErrorBody](amazon_dms/errors/describe_data_providers_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_dms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def modify_data_provider(x_amz_target: XAmzTargetModifyDataProviderOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ModifyDataProviderErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Modifies the specified data provider using the provided settings. Required permissions: dms:UpdateDataProvider. For more information, see Actions, resources, and condition keys for Database Migration Service. You must remove the data provider from all migration projects before you can modify it.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.data_provider_api.with_raw_response.modify_data_provider(
    XAmzTargetModifyDataProvider.AMAZON_DM_SV20160101_MODIFY_DATA_PROVIDER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ModifyDataProviderErrorBody
```

**Async**

```python
result = await async_client.data_provider_api.with_raw_response.modify_data_provider(
    XAmzTargetModifyDataProvider.AMAZON_DM_SV20160101_MODIFY_DATA_PROVIDER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ModifyDataProviderErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetModifyDataProviderOrStr](amazon_dms/models/enums/x_amz_target_modify_data_provider.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dms/core/results.py)&#91;None, [ModifyDataProviderErrorBody](amazon_dms/errors/modify_data_provider_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ModifyDataProviderErrorBody](amazon_dms/errors/modify_data_provider_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_dms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Endpoints

> Source: [Endpoints](amazon_dms/apis/endpoints.py)

<details>
<summary><code>def create_endpoint2(x_amz_target: XAmzTargetCreateEndpointOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateEndpoint2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates an endpoint using the provided settings. For a MySQL source or target endpoint, don't explicitly specify the database using the DatabaseName request parameter on the CreateEndpoint API call. Specifying DatabaseName when you create a MySQL endpoint replicates all the task tables to this single database. For MySQL endpoints, you specify the database only when you specify the schema in the table-mapping rules of the DMS task.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.endpoints.with_raw_response.create_endpoint2(
    XAmzTargetCreateEndpoint.AMAZON_DM_SV20160101_CREATE_ENDPOINT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateEndpoint2ErrorBody
```

**Async**

```python
result = await async_client.endpoints.with_raw_response.create_endpoint2(
    XAmzTargetCreateEndpoint.AMAZON_DM_SV20160101_CREATE_ENDPOINT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateEndpoint2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetCreateEndpointOrStr](amazon_dms/models/enums/x_amz_target_create_endpoint.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dms/core/results.py)&#91;None, [CreateEndpoint2ErrorBody](amazon_dms/errors/create_endpoint2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateEndpoint2ErrorBody](amazon_dms/errors/create_endpoint2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_dms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_endpoint2(x_amz_target: XAmzTargetDeleteEndpointOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteEndpoint2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the specified endpoint. All tasks associated with the endpoint must be deleted before you can delete the endpoint.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.endpoints.with_raw_response.delete_endpoint2(
    XAmzTargetDeleteEndpoint.AMAZON_DM_SV20160101_DELETE_ENDPOINT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteEndpoint2ErrorBody
```

**Async**

```python
result = await async_client.endpoints.with_raw_response.delete_endpoint2(
    XAmzTargetDeleteEndpoint.AMAZON_DM_SV20160101_DELETE_ENDPOINT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteEndpoint2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteEndpointOrStr](amazon_dms/models/enums/x_amz_target_delete_endpoint.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dms/core/results.py)&#91;None, [DeleteEndpoint2ErrorBody](amazon_dms/errors/delete_endpoint2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteEndpoint2ErrorBody](amazon_dms/errors/delete_endpoint2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_dms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_endpoints2(x_amz_target: XAmzTargetDescribeEndpointsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeEndpoints2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about the endpoints for your account in the current region.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.endpoints.with_raw_response.describe_endpoints2(
    XAmzTargetDescribeEndpoints.AMAZON_DM_SV20160101_DESCRIBE_ENDPOINTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeEndpoints2ErrorBody
```

**Async**

```python
result = await async_client.endpoints.with_raw_response.describe_endpoints2(
    XAmzTargetDescribeEndpoints.AMAZON_DM_SV20160101_DESCRIBE_ENDPOINTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeEndpoints2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeEndpointsOrStr](amazon_dms/models/enums/x_amz_target_describe_endpoints.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dms/core/results.py)&#91;None, [DescribeEndpoints2ErrorBody](amazon_dms/errors/describe_endpoints2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeEndpoints2ErrorBody](amazon_dms/errors/describe_endpoints2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_dms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def modify_endpoint2(x_amz_target: XAmzTargetModifyEndpointOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ModifyEndpoint2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Modifies the specified endpoint. For a MySQL source or target endpoint, don't explicitly specify the database using the DatabaseName request parameter on the ModifyEndpoint API call. Specifying DatabaseName when you modify a MySQL endpoint replicates all the task tables to this single database. For MySQL endpoints, you specify the database only when you specify the schema in the table-mapping rules of the DMS task.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.endpoints.with_raw_response.modify_endpoint2(
    XAmzTargetModifyEndpoint.AMAZON_DM_SV20160101_MODIFY_ENDPOINT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ModifyEndpoint2ErrorBody
```

**Async**

```python
result = await async_client.endpoints.with_raw_response.modify_endpoint2(
    XAmzTargetModifyEndpoint.AMAZON_DM_SV20160101_MODIFY_ENDPOINT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ModifyEndpoint2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetModifyEndpointOrStr](amazon_dms/models/enums/x_amz_target_modify_endpoint.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dms/core/results.py)&#91;None, [ModifyEndpoint2ErrorBody](amazon_dms/errors/modify_endpoint2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ModifyEndpoint2ErrorBody](amazon_dms/errors/modify_endpoint2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_dms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## InstanceProfileApi

> Source: [InstanceProfileApi](amazon_dms/apis/instance_profile_api.py)

<details>
<summary><code>def create_instance_profile(x_amz_target: XAmzTargetAwsDatabaseMigrationServiceInstanceProfileApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateInstanceProfileErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates the instance profile using the specified parameters. Required permissions: dms:CreateInstanceProfile. For more information, see Actions, resources, and condition keys for Database Migration Service.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.instance_profile_api.with_raw_response.create_instance_profile(
    XAmzTargetAwsDatabaseMigrationServiceInstanceProfileApi.AMAZON_DM_SV20160101_CREATE_INSTANCE_PROFILE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateInstanceProfileErrorBody
```

**Async**

```python
result = await async_client.instance_profile_api.with_raw_response.create_instance_profile(
    XAmzTargetAwsDatabaseMigrationServiceInstanceProfileApi.AMAZON_DM_SV20160101_CREATE_INSTANCE_PROFILE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateInstanceProfileErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsDatabaseMigrationServiceInstanceProfileApiOrStr](amazon_dms/models/enums/x_amz_target_aws_database_migration_service_instance_profile_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dms/core/results.py)&#91;None, [CreateInstanceProfileErrorBody](amazon_dms/errors/create_instance_profile_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateInstanceProfileErrorBody](amazon_dms/errors/create_instance_profile_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_dms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_instance_profile(x_amz_target: XAmzTargetDeleteInstanceProfileOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteInstanceProfileErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the specified instance profile. Required permissions: dms:DeleteInstanceProfile. For more information, see Actions, resources, and condition keys for Database Migration Service. All migration projects associated with the instance profile must be deleted or modified before you can delete the instance profile.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.instance_profile_api.with_raw_response.delete_instance_profile(
    XAmzTargetDeleteInstanceProfile.AMAZON_DM_SV20160101_DELETE_INSTANCE_PROFILE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteInstanceProfileErrorBody
```

**Async**

```python
result = await async_client.instance_profile_api.with_raw_response.delete_instance_profile(
    XAmzTargetDeleteInstanceProfile.AMAZON_DM_SV20160101_DELETE_INSTANCE_PROFILE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteInstanceProfileErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteInstanceProfileOrStr](amazon_dms/models/enums/x_amz_target_delete_instance_profile.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dms/core/results.py)&#91;None, [DeleteInstanceProfileErrorBody](amazon_dms/errors/delete_instance_profile_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteInstanceProfileErrorBody](amazon_dms/errors/delete_instance_profile_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_dms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_instance_profiles(x_amz_target: XAmzTargetDescribeInstanceProfilesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeInstanceProfilesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a paginated list of instance profiles for your account in the current region. Required permissions: dms:ListInstanceProfiles. For more information, see Actions, resources, and condition keys for Database Migration Service.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.instance_profile_api.with_raw_response.describe_instance_profiles(
    XAmzTargetDescribeInstanceProfiles.AMAZON_DM_SV20160101_DESCRIBE_INSTANCE_PROFILES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeInstanceProfilesErrorBody
```

**Async**

```python
result = await async_client.instance_profile_api.with_raw_response.describe_instance_profiles(
    XAmzTargetDescribeInstanceProfiles.AMAZON_DM_SV20160101_DESCRIBE_INSTANCE_PROFILES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeInstanceProfilesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeInstanceProfilesOrStr](amazon_dms/models/enums/x_amz_target_describe_instance_profiles.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dms/core/results.py)&#91;None, [DescribeInstanceProfilesErrorBody](amazon_dms/errors/describe_instance_profiles_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeInstanceProfilesErrorBody](amazon_dms/errors/describe_instance_profiles_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_dms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def modify_instance_profile(x_amz_target: XAmzTargetModifyInstanceProfileOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ModifyInstanceProfileErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Modifies the specified instance profile using the provided parameters. Required permissions: dms:UpdateInstanceProfile. For more information, see Actions, resources, and condition keys for Database Migration Service. All migration projects associated with the instance profile must be deleted or modified before you can modify the instance profile.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.instance_profile_api.with_raw_response.modify_instance_profile(
    XAmzTargetModifyInstanceProfile.AMAZON_DM_SV20160101_MODIFY_INSTANCE_PROFILE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ModifyInstanceProfileErrorBody
```

**Async**

```python
result = await async_client.instance_profile_api.with_raw_response.modify_instance_profile(
    XAmzTargetModifyInstanceProfile.AMAZON_DM_SV20160101_MODIFY_INSTANCE_PROFILE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ModifyInstanceProfileErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetModifyInstanceProfileOrStr](amazon_dms/models/enums/x_amz_target_modify_instance_profile.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dms/core/results.py)&#91;None, [ModifyInstanceProfileErrorBody](amazon_dms/errors/modify_instance_profile_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ModifyInstanceProfileErrorBody](amazon_dms/errors/modify_instance_profile_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_dms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## MetadataModelAssessment

> Source: [MetadataModelAssessment](amazon_dms/apis/metadata_model_assessment.py)

<details>
<summary><code>def describe_metadata_model_assessments(x_amz_target: XAmzTargetAwsDatabaseMigrationServiceMetadataModelAssessmentApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeMetadataModelAssessmentsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a paginated list of metadata model assessment requests for a migration project, initiated by StartMetadataModelAssessment. Required permissions: dms:ListMetadataModelAssessments. For more information, see Actions, resources, and condition keys for Database Migration Service.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.metadata_model_assessment.with_raw_response.describe_metadata_model_assessments(
    XAmzTargetAwsDatabaseMigrationServiceMetadataModelAssessmentApi.AMAZON_DM_SV20160101_DESCRIBE_METADATA_MODEL_ASSESSMENTS,
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeMetadataModelAssessmentsErrorBody
```

**Async**

```python
result = await async_client.metadata_model_assessment.with_raw_response.describe_metadata_model_assessments(
    XAmzTargetAwsDatabaseMigrationServiceMetadataModelAssessmentApi.AMAZON_DM_SV20160101_DESCRIBE_METADATA_MODEL_ASSESSMENTS,
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeMetadataModelAssessmentsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsDatabaseMigrationServiceMetadataModelAssessmentApiOrStr](amazon_dms/models/enums/x_amz_target_aws_database_migration_service_metadata_model_assessment_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dms/core/results.py)&#91;None, [DescribeMetadataModelAssessmentsErrorBody](amazon_dms/errors/describe_metadata_model_assessments_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeMetadataModelAssessmentsErrorBody](amazon_dms/errors/describe_metadata_model_assessments_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_dms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def export_metadata_model_assessment(x_amz_target: XAmzTargetExportMetadataModelAssessmentOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ExportMetadataModelAssessmentErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Saves a copy of a database migration assessment report to your Amazon S3 bucket. DMS can save your assessment report as a comma-separated value (CSV) or a PDF file. Required permissions: dms:ExportMetadataModelAssessment. For more information, see Actions, resources, and condition keys for Database Migration Service.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.metadata_model_assessment.with_raw_response.export_metadata_model_assessment(
    XAmzTargetExportMetadataModelAssessment.AMAZON_DM_SV20160101_EXPORT_METADATA_MODEL_ASSESSMENT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ExportMetadataModelAssessmentErrorBody
```

**Async**

```python
result = await async_client.metadata_model_assessment.with_raw_response.export_metadata_model_assessment(
    XAmzTargetExportMetadataModelAssessment.AMAZON_DM_SV20160101_EXPORT_METADATA_MODEL_ASSESSMENT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ExportMetadataModelAssessmentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetExportMetadataModelAssessmentOrStr](amazon_dms/models/enums/x_amz_target_export_metadata_model_assessment.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dms/core/results.py)&#91;None, [ExportMetadataModelAssessmentErrorBody](amazon_dms/errors/export_metadata_model_assessment_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ExportMetadataModelAssessmentErrorBody](amazon_dms/errors/export_metadata_model_assessment_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_dms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_metadata_model_assessment(x_amz_target: XAmzTargetStartMetadataModelAssessmentOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, StartMetadataModelAssessmentErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Queues an assessment of the selected source metadata models (database objects such as tables, views, and procedures) to evaluate conversion complexity to the target database format. If other requests created by Start* operations are already in the migration project's queue, the assessment begins after they complete. The assessment request loads metadata models that are not yet in the metadata tree, but does not reload metadata models that are already present. If your source database has changed since the metadata was loaded, refresh the affected metadata models with StartMetadataModelImport before calling this operation. To check the status of the assessment request, call DescribeMetadataModelAssessments using the returned RequestIdentifier as a filter. To export the conversion assessment report after the request completes successfully, call ExportMetadataModelAssessment. Required permissions: dms:StartMetadataModelAssessment. For more information, see Actions, resources, and condition keys for Database Migration Service.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.metadata_model_assessment.with_raw_response.start_metadata_model_assessment(
    XAmzTargetStartMetadataModelAssessment.AMAZON_DM_SV20160101_START_METADATA_MODEL_ASSESSMENT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartMetadataModelAssessmentErrorBody
```

**Async**

```python
result = await async_client.metadata_model_assessment.with_raw_response.start_metadata_model_assessment(
    XAmzTargetStartMetadataModelAssessment.AMAZON_DM_SV20160101_START_METADATA_MODEL_ASSESSMENT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartMetadataModelAssessmentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetStartMetadataModelAssessmentOrStr](amazon_dms/models/enums/x_amz_target_start_metadata_model_assessment.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dms/core/results.py)&#91;None, [StartMetadataModelAssessmentErrorBody](amazon_dms/errors/start_metadata_model_assessment_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[StartMetadataModelAssessmentErrorBody](amazon_dms/errors/start_metadata_model_assessment_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_dms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## MetadataModelConversion

> Source: [MetadataModelConversion](amazon_dms/apis/metadata_model_conversion.py)

<details>
<summary><code>def cancel_metadata_model_conversion(x_amz_target: XAmzTargetAwsDatabaseMigrationServiceMetadataModelConversionApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CancelMetadataModelConversionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Cancels a single metadata model conversion operation that was started with StartMetadataModelConversion. Required permissions: dms:CancelMetadataModelConversion. For more information, see Actions, resources, and condition keys for Database Migration Service.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.metadata_model_conversion.with_raw_response.cancel_metadata_model_conversion(
    XAmzTargetAwsDatabaseMigrationServiceMetadataModelConversionApi.AMAZON_DM_SV20160101_CANCEL_METADATA_MODEL_CONVERSION,
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CancelMetadataModelConversionErrorBody
```

**Async**

```python
result = await async_client.metadata_model_conversion.with_raw_response.cancel_metadata_model_conversion(
    XAmzTargetAwsDatabaseMigrationServiceMetadataModelConversionApi.AMAZON_DM_SV20160101_CANCEL_METADATA_MODEL_CONVERSION,
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CancelMetadataModelConversionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsDatabaseMigrationServiceMetadataModelConversionApiOrStr](amazon_dms/models/enums/x_amz_target_aws_database_migration_service_metadata_model_conversion_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dms/core/results.py)&#91;None, [CancelMetadataModelConversionErrorBody](amazon_dms/errors/cancel_metadata_model_conversion_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CancelMetadataModelConversionErrorBody](amazon_dms/errors/cancel_metadata_model_conversion_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_dms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_metadata_model_conversions(x_amz_target: XAmzTargetDescribeMetadataModelConversionsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeMetadataModelConversionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a paginated list of metadata model conversion requests for a migration project, initiated by StartMetadataModelConversion. To cancel a queued or in-progress request, call CancelMetadataModelConversion. Required permissions: dms:ListMetadataModelConversions. For more information, see Actions, resources, and condition keys for Database Migration Service.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.metadata_model_conversion.with_raw_response.describe_metadata_model_conversions(
    XAmzTargetDescribeMetadataModelConversions.AMAZON_DM_SV20160101_DESCRIBE_METADATA_MODEL_CONVERSIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeMetadataModelConversionsErrorBody
```

**Async**

```python
result = await async_client.metadata_model_conversion.with_raw_response.describe_metadata_model_conversions(
    XAmzTargetDescribeMetadataModelConversions.AMAZON_DM_SV20160101_DESCRIBE_METADATA_MODEL_CONVERSIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeMetadataModelConversionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeMetadataModelConversionsOrStr](amazon_dms/models/enums/x_amz_target_describe_metadata_model_conversions.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dms/core/results.py)&#91;None, [DescribeMetadataModelConversionsErrorBody](amazon_dms/errors/describe_metadata_model_conversions_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeMetadataModelConversionsErrorBody](amazon_dms/errors/describe_metadata_model_conversions_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_dms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_metadata_model_conversion(x_amz_target: XAmzTargetStartMetadataModelConversionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, StartMetadataModelConversionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Queues a conversion of the selected source metadata models (database objects such as tables, views, and procedures) to the target database format. If other requests created by Start* operations are already in the migration project's queue, the conversion begins after they complete. The conversion request loads metadata models that are not yet in the metadata tree, but does not reload metadata models that are already present. If your source database has changed since the metadata was loaded, refresh the affected metadata models with StartMetadataModelImport before calling this operation. If converted objects already exist in the target metadata tree, the conversion overwrites them, including any manual edits. To check the status of the conversion request, call DescribeMetadataModelConversions using the returned RequestIdentifier as a filter. To cancel a queued or in-progress request, call CancelMetadataModelConversion with the returned RequestIdentifier. After the conversion completes successfully: To export a post-conversion assessment report, call ExportMetadataModelAssessment. To retrieve converted code, use any of the following options: DescribeMetadataModel and DescribeMetadata

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.metadata_model_conversion.with_raw_response.start_metadata_model_conversion(
    XAmzTargetStartMetadataModelConversion.AMAZON_DM_SV20160101_START_METADATA_MODEL_CONVERSION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartMetadataModelConversionErrorBody
```

**Async**

```python
result = await async_client.metadata_model_conversion.with_raw_response.start_metadata_model_conversion(
    XAmzTargetStartMetadataModelConversion.AMAZON_DM_SV20160101_START_METADATA_MODEL_CONVERSION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartMetadataModelConversionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetStartMetadataModelConversionOrStr](amazon_dms/models/enums/x_amz_target_start_metadata_model_conversion.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dms/core/results.py)&#91;None, [StartMetadataModelConversionErrorBody](amazon_dms/errors/start_metadata_model_conversion_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[StartMetadataModelConversionErrorBody](amazon_dms/errors/start_metadata_model_conversion_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_dms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## MetadataModelCreation

> Source: [MetadataModelCreation](amazon_dms/apis/metadata_model_creation.py)

<details>
<summary><code>def cancel_metadata_model_creation(x_amz_target: XAmzTargetAwsDatabaseMigrationServiceMetadataModelCreationApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CancelMetadataModelCreationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Cancels a single metadata model creation operation that was started with StartMetadataModelCreation. Required permissions: dms:CancelMetadataModelCreation. For more information, see Actions, resources, and condition keys for Database Migration Service.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.metadata_model_creation.with_raw_response.cancel_metadata_model_creation(
    XAmzTargetAwsDatabaseMigrationServiceMetadataModelCreationApi.AMAZON_DM_SV20160101_CANCEL_METADATA_MODEL_CREATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CancelMetadataModelCreationErrorBody
```

**Async**

```python
result = await async_client.metadata_model_creation.with_raw_response.cancel_metadata_model_creation(
    XAmzTargetAwsDatabaseMigrationServiceMetadataModelCreationApi.AMAZON_DM_SV20160101_CANCEL_METADATA_MODEL_CREATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CancelMetadataModelCreationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsDatabaseMigrationServiceMetadataModelCreationApiOrStr](amazon_dms/models/enums/x_amz_target_aws_database_migration_service_metadata_model_creation_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dms/core/results.py)&#91;None, [CancelMetadataModelCreationErrorBody](amazon_dms/errors/cancel_metadata_model_creation_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CancelMetadataModelCreationErrorBody](amazon_dms/errors/cancel_metadata_model_creation_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_dms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_metadata_model_creations(x_amz_target: XAmzTargetDescribeMetadataModelCreationsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeMetadataModelCreationsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a paginated list of metadata model creation requests for a migration project, initiated by StartMetadataModelCreation. To cancel a queued or in-progress request, call CancelMetadataModelCreation. Required permissions: dms:DescribeMetadataModelCreations. For more information, see Actions, resources, and condition keys for Database Migration Service.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.metadata_model_creation.with_raw_response.describe_metadata_model_creations(
    XAmzTargetDescribeMetadataModelCreations.AMAZON_DM_SV20160101_DESCRIBE_METADATA_MODEL_CREATIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeMetadataModelCreationsErrorBody
```

**Async**

```python
result = await async_client.metadata_model_creation.with_raw_response.describe_metadata_model_creations(
    XAmzTargetDescribeMetadataModelCreations.AMAZON_DM_SV20160101_DESCRIBE_METADATA_MODEL_CREATIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeMetadataModelCreationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeMetadataModelCreationsOrStr](amazon_dms/models/enums/x_amz_target_describe_metadata_model_creations.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dms/core/results.py)&#91;None, [DescribeMetadataModelCreationsErrorBody](amazon_dms/errors/describe_metadata_model_creations_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeMetadataModelCreationsErrorBody](amazon_dms/errors/describe_metadata_model_creations_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_dms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_metadata_model_creation(x_amz_target: XAmzTargetStartMetadataModelCreationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, StartMetadataModelCreationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Queues the creation of a metadata model in the source metadata tree. If other requests created by Start* operations are already in the migration project's queue, the creation begins after they complete. This operation supports only Microsoft SQL Server to Aurora PostgreSQL and Microsoft SQL Server to Amazon RDS for PostgreSQL conversion paths. To check the status of the creation request, call DescribeMetadataModelCreations using the returned RequestIdentifier as a filter. To cancel a queued or in-progress request, call CancelMetadataModelCreation with the returned RequestIdentifier. Calling StartMetadataModelImport with Refresh deletes metadata models created by this operation. After the creation completes successfully: To evaluate conversion complexity, call StartMetadataModelAssessment. To convert to the target database format, call StartMetadataModelConversion. Required permissions: dms:StartMetadataModelCreation. For more information, see Actions, resources, and condition keys for Database Migration Service.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.metadata_model_creation.with_raw_response.start_metadata_model_creation(
    XAmzTargetStartMetadataModelCreation.AMAZON_DM_SV20160101_START_METADATA_MODEL_CREATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartMetadataModelCreationErrorBody
```

**Async**

```python
result = await async_client.metadata_model_creation.with_raw_response.start_metadata_model_creation(
    XAmzTargetStartMetadataModelCreation.AMAZON_DM_SV20160101_START_METADATA_MODEL_CREATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartMetadataModelCreationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetStartMetadataModelCreationOrStr](amazon_dms/models/enums/x_amz_target_start_metadata_model_creation.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dms/core/results.py)&#91;None, [StartMetadataModelCreationErrorBody](amazon_dms/errors/start_metadata_model_creation_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[StartMetadataModelCreationErrorBody](amazon_dms/errors/start_metadata_model_creation_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_dms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## MigrationProjectApi

> Source: [MigrationProjectApi](amazon_dms/apis/migration_project_api.py)

<details>
<summary><code>def create_migration_project(x_amz_target: XAmzTargetAwsDatabaseMigrationServiceMigrationProjectApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateMigrationProjectErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates the migration project using the specified parameters. You can run this action only after you create an instance profile and data providers using CreateInstanceProfile and CreateDataProvider. Required permissions: dms:CreateMigrationProject. For more information, see Actions, resources, and condition keys for Database Migration Service.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.migration_project_api.with_raw_response.create_migration_project(
    XAmzTargetAwsDatabaseMigrationServiceMigrationProjectApi.AMAZON_DM_SV20160101_CREATE_MIGRATION_PROJECT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateMigrationProjectErrorBody
```

**Async**

```python
result = await async_client.migration_project_api.with_raw_response.create_migration_project(
    XAmzTargetAwsDatabaseMigrationServiceMigrationProjectApi.AMAZON_DM_SV20160101_CREATE_MIGRATION_PROJECT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateMigrationProjectErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsDatabaseMigrationServiceMigrationProjectApiOrStr](amazon_dms/models/enums/x_amz_target_aws_database_migration_service_migration_project_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dms/core/results.py)&#91;None, [CreateMigrationProjectErrorBody](amazon_dms/errors/create_migration_project_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateMigrationProjectErrorBody](amazon_dms/errors/create_migration_project_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_dms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_migration_project(x_amz_target: XAmzTargetDeleteMigrationProjectOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteMigrationProjectErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the specified migration project. Required permissions: dms:DeleteMigrationProject. For more information, see Actions, resources, and condition keys for Database Migration Service. The migration project must be closed before you can delete it.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.migration_project_api.with_raw_response.delete_migration_project(
    XAmzTargetDeleteMigrationProject.AMAZON_DM_SV20160101_DELETE_MIGRATION_PROJECT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteMigrationProjectErrorBody
```

**Async**

```python
result = await async_client.migration_project_api.with_raw_response.delete_migration_project(
    XAmzTargetDeleteMigrationProject.AMAZON_DM_SV20160101_DELETE_MIGRATION_PROJECT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteMigrationProjectErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteMigrationProjectOrStr](amazon_dms/models/enums/x_amz_target_delete_migration_project.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dms/core/results.py)&#91;None, [DeleteMigrationProjectErrorBody](amazon_dms/errors/delete_migration_project_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteMigrationProjectErrorBody](amazon_dms/errors/delete_migration_project_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_dms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_migration_projects(x_amz_target: XAmzTargetDescribeMigrationProjectsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeMigrationProjectsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a paginated list of migration projects for your account in the current region. Required permissions: dms:ListMigrationProjects. For more information, see Actions, resources, and condition keys for Database Migration Service.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.migration_project_api.with_raw_response.describe_migration_projects(
    XAmzTargetDescribeMigrationProjects.AMAZON_DM_SV20160101_DESCRIBE_MIGRATION_PROJECTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeMigrationProjectsErrorBody
```

**Async**

```python
result = await async_client.migration_project_api.with_raw_response.describe_migration_projects(
    XAmzTargetDescribeMigrationProjects.AMAZON_DM_SV20160101_DESCRIBE_MIGRATION_PROJECTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeMigrationProjectsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeMigrationProjectsOrStr](amazon_dms/models/enums/x_amz_target_describe_migration_projects.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dms/core/results.py)&#91;None, [DescribeMigrationProjectsErrorBody](amazon_dms/errors/describe_migration_projects_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeMigrationProjectsErrorBody](amazon_dms/errors/describe_migration_projects_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_dms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def modify_migration_project(x_amz_target: XAmzTargetModifyMigrationProjectOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ModifyMigrationProjectErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Modifies the specified migration project using the provided parameters. Required permissions: dms:UpdateMigrationProject. For more information, see Actions, resources, and condition keys for Database Migration Service. The migration project must be closed before you can modify it.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.migration_project_api.with_raw_response.modify_migration_project(
    XAmzTargetModifyMigrationProject.AMAZON_DM_SV20160101_MODIFY_MIGRATION_PROJECT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ModifyMigrationProjectErrorBody
```

**Async**

```python
result = await async_client.migration_project_api.with_raw_response.modify_migration_project(
    XAmzTargetModifyMigrationProject.AMAZON_DM_SV20160101_MODIFY_MIGRATION_PROJECT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ModifyMigrationProjectErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetModifyMigrationProjectOrStr](amazon_dms/models/enums/x_amz_target_modify_migration_project.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dms/core/results.py)&#91;None, [ModifyMigrationProjectErrorBody](amazon_dms/errors/modify_migration_project_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ModifyMigrationProjectErrorBody](amazon_dms/errors/modify_migration_project_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_dms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Operations

> Source: [Operations](amazon_dms/apis/operations.py)

<details>
<summary><code>def describe_conversion_configuration(x_amz_target: XAmzTargetDescribeConversionConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeConversionConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns configuration parameters for a schema conversion project. Required permissions: dms:DescribeConversionConfiguration. For more information, see Actions, resources, and condition keys for Database Migration Service.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.describe_conversion_configuration(
    XAmzTargetDescribeConversionConfiguration.AMAZON_DM_SV20160101_DESCRIBE_CONVERSION_CONFIGURATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeConversionConfigurationErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.describe_conversion_configuration(
    XAmzTargetDescribeConversionConfiguration.AMAZON_DM_SV20160101_DESCRIBE_CONVERSION_CONFIGURATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeConversionConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeConversionConfigurationOrStr](amazon_dms/models/enums/x_amz_target_describe_conversion_configuration.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dms/core/results.py)&#91;None, [DescribeConversionConfigurationErrorBody](amazon_dms/errors/describe_conversion_configuration_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeConversionConfigurationErrorBody](amazon_dms/errors/describe_conversion_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_dms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_engine_versions(x_amz_target: XAmzTargetDescribeEngineVersionsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about the replication instance versions used in the project.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.describe_engine_versions(
    XAmzTargetDescribeEngineVersions.AMAZON_DM_SV20160101_DESCRIBE_ENGINE_VERSIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.operations.with_raw_response.describe_engine_versions(
    XAmzTargetDescribeEngineVersions.AMAZON_DM_SV20160101_DESCRIBE_ENGINE_VERSIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeEngineVersionsOrStr](amazon_dms/models/enums/x_amz_target_describe_engine_versions.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dms/core/results.py)&#91;None, [RawError](amazon_dms/core/results.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RawError](amazon_dms/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_extension_pack_associations(x_amz_target: XAmzTargetDescribeExtensionPackAssociationsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a paginated list of extension pack installation requests for a migration project, initiated by StartExtensionPackAssociation. Required permissions: dms:ListExtensionPacks. For more information, see Actions, resources, and condition keys for Database Migration Service.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.describe_extension_pack_associations(
    XAmzTargetDescribeExtensionPackAssociations.AMAZON_DM_SV20160101_DESCRIBE_EXTENSION_PACK_ASSOCIATIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.operations.with_raw_response.describe_extension_pack_associations(
    XAmzTargetDescribeExtensionPackAssociations.AMAZON_DM_SV20160101_DESCRIBE_EXTENSION_PACK_ASSOCIATIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeExtensionPackAssociationsOrStr](amazon_dms/models/enums/x_amz_target_describe_extension_pack_associations.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dms/core/results.py)&#91;None, [RawError](amazon_dms/core/results.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RawError](amazon_dms/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_metadata_model(x_amz_target: XAmzTargetDescribeMetadataModelOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeMetadataModelErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets detailed information about the specified metadata model, including its definition and corresponding converted objects in the target database if applicable. Required permissions: dms:DescribeMetadataModel. For more information, see Actions, resources, and condition keys for Database Migration Service.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.describe_metadata_model(
    XAmzTargetDescribeMetadataModel.AMAZON_DM_SV20160101_DESCRIBE_METADATA_MODEL
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeMetadataModelErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.describe_metadata_model(
    XAmzTargetDescribeMetadataModel.AMAZON_DM_SV20160101_DESCRIBE_METADATA_MODEL
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeMetadataModelErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeMetadataModelOrStr](amazon_dms/models/enums/x_amz_target_describe_metadata_model.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dms/core/results.py)&#91;None, [DescribeMetadataModelErrorBody](amazon_dms/errors/describe_metadata_model_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeMetadataModelErrorBody](amazon_dms/errors/describe_metadata_model_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_dms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_metadata_model_children(x_amz_target: XAmzTargetDescribeMetadataModelChildrenOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeMetadataModelChildrenErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets a list of child metadata models for the specified metadata model in the database hierarchy. Required permissions: dms:DescribeMetadataModelChildren. For more information, see Actions, resources, and condition keys for Database Migration Service.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.describe_metadata_model_children(
    XAmzTargetDescribeMetadataModelChildren.AMAZON_DM_SV20160101_DESCRIBE_METADATA_MODEL_CHILDREN
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeMetadataModelChildrenErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.describe_metadata_model_children(
    XAmzTargetDescribeMetadataModelChildren.AMAZON_DM_SV20160101_DESCRIBE_METADATA_MODEL_CHILDREN
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeMetadataModelChildrenErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeMetadataModelChildrenOrStr](amazon_dms/models/enums/x_amz_target_describe_metadata_model_children.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dms/core/results.py)&#91;None, [DescribeMetadataModelChildrenErrorBody](amazon_dms/errors/describe_metadata_model_children_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeMetadataModelChildrenErrorBody](amazon_dms/errors/describe_metadata_model_children_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_dms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_metadata_model_exports_as_script(x_amz_target: XAmzTargetDescribeMetadataModelExportsAsScriptOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeMetadataModelExportsAsScriptErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a paginated list of metadata model export requests for a migration project, initiated by StartMetadataModelExportAsScript. Required permissions: dms:ListMetadataModelExports. For more information, see Actions, resources, and condition keys for Database Migration Service.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.describe_metadata_model_exports_as_script(
    XAmzTargetDescribeMetadataModelExportsAsScript.AMAZON_DM_SV20160101_DESCRIBE_METADATA_MODEL_EXPORTS_AS_SCRIPT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeMetadataModelExportsAsScriptErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.describe_metadata_model_exports_as_script(
    XAmzTargetDescribeMetadataModelExportsAsScript.AMAZON_DM_SV20160101_DESCRIBE_METADATA_MODEL_EXPORTS_AS_SCRIPT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeMetadataModelExportsAsScriptErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeMetadataModelExportsAsScriptOrStr](amazon_dms/models/enums/x_amz_target_describe_metadata_model_exports_as_script.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dms/core/results.py)&#91;None, [DescribeMetadataModelExportsAsScriptErrorBody](amazon_dms/errors/describe_metadata_model_exports_as_script_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeMetadataModelExportsAsScriptErrorBody](amazon_dms/errors/describe_metadata_model_exports_as_script_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_dms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_metadata_model_exports_to_target(x_amz_target: XAmzTargetDescribeMetadataModelExportsToTargetOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeMetadataModelExportsToTargetErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a paginated list of metadata model export requests for a migration project, initiated by StartMetadataModelExportToTarget. Required permissions: dms:ListMetadataModelExports. For more information, see Actions, resources, and condition keys for Database Migration Service.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.describe_metadata_model_exports_to_target(
    XAmzTargetDescribeMetadataModelExportsToTarget.AMAZON_DM_SV20160101_DESCRIBE_METADATA_MODEL_EXPORTS_TO_TARGET
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeMetadataModelExportsToTargetErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.describe_metadata_model_exports_to_target(
    XAmzTargetDescribeMetadataModelExportsToTarget.AMAZON_DM_SV20160101_DESCRIBE_METADATA_MODEL_EXPORTS_TO_TARGET
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeMetadataModelExportsToTargetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeMetadataModelExportsToTargetOrStr](amazon_dms/models/enums/x_amz_target_describe_metadata_model_exports_to_target.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dms/core/results.py)&#91;None, [DescribeMetadataModelExportsToTargetErrorBody](amazon_dms/errors/describe_metadata_model_exports_to_target_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeMetadataModelExportsToTargetErrorBody](amazon_dms/errors/describe_metadata_model_exports_to_target_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_dms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_metadata_model_imports(x_amz_target: XAmzTargetDescribeMetadataModelImportsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeMetadataModelImportsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a paginated list of metadata model import requests for a migration project, initiated by StartMetadataModelImport. Required permissions: dms:DescribeMetadataModelImports. For more information, see Actions, resources, and condition keys for Database Migration Service.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.describe_metadata_model_imports(
    XAmzTargetDescribeMetadataModelImports.AMAZON_DM_SV20160101_DESCRIBE_METADATA_MODEL_IMPORTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeMetadataModelImportsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.describe_metadata_model_imports(
    XAmzTargetDescribeMetadataModelImports.AMAZON_DM_SV20160101_DESCRIBE_METADATA_MODEL_IMPORTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeMetadataModelImportsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeMetadataModelImportsOrStr](amazon_dms/models/enums/x_amz_target_describe_metadata_model_imports.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dms/core/results.py)&#91;None, [DescribeMetadataModelImportsErrorBody](amazon_dms/errors/describe_metadata_model_imports_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeMetadataModelImportsErrorBody](amazon_dms/errors/describe_metadata_model_imports_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_dms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_replication_table_statistics(x_amz_target: XAmzTargetDescribeReplicationTableStatisticsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeReplicationTableStatisticsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns table and schema statistics for one or more provisioned replications that use a given DMS Serverless replication configuration.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.describe_replication_table_statistics(
    XAmzTargetDescribeReplicationTableStatistics.AMAZON_DM_SV20160101_DESCRIBE_REPLICATION_TABLE_STATISTICS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeReplicationTableStatisticsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.describe_replication_table_statistics(
    XAmzTargetDescribeReplicationTableStatistics.AMAZON_DM_SV20160101_DESCRIBE_REPLICATION_TABLE_STATISTICS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeReplicationTableStatisticsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeReplicationTableStatisticsOrStr](amazon_dms/models/enums/x_amz_target_describe_replication_table_statistics.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dms/core/results.py)&#91;None, [DescribeReplicationTableStatisticsErrorBody](amazon_dms/errors/describe_replication_table_statistics_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeReplicationTableStatisticsErrorBody](amazon_dms/errors/describe_replication_table_statistics_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_dms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_target_selection_rules(x_amz_target: XAmzTargetGetTargetSelectionRulesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetTargetSelectionRulesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Converts source selection rules into their target counterparts for schema conversion operations. Required permissions: dms:GetTargetSelectionRules. For more information, see Actions, resources, and condition keys for Database Migration Service.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_target_selection_rules(
    XAmzTargetGetTargetSelectionRules.AMAZON_DM_SV20160101_GET_TARGET_SELECTION_RULES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetTargetSelectionRulesErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_target_selection_rules(
    XAmzTargetGetTargetSelectionRules.AMAZON_DM_SV20160101_GET_TARGET_SELECTION_RULES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetTargetSelectionRulesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetTargetSelectionRulesOrStr](amazon_dms/models/enums/x_amz_target_get_target_selection_rules.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dms/core/results.py)&#91;None, [GetTargetSelectionRulesErrorBody](amazon_dms/errors/get_target_selection_rules_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetTargetSelectionRulesErrorBody](amazon_dms/errors/get_target_selection_rules_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_dms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def modify_conversion_configuration(x_amz_target: XAmzTargetModifyConversionConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ModifyConversionConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Modifies the specified schema conversion configuration using the provided parameters. Required permissions: dms:UpdateConversionConfiguration. For more information, see Actions, resources, and condition keys for Database Migration Service.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.modify_conversion_configuration(
    XAmzTargetModifyConversionConfiguration.AMAZON_DM_SV20160101_MODIFY_CONVERSION_CONFIGURATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ModifyConversionConfigurationErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.modify_conversion_configuration(
    XAmzTargetModifyConversionConfiguration.AMAZON_DM_SV20160101_MODIFY_CONVERSION_CONFIGURATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ModifyConversionConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetModifyConversionConfigurationOrStr](amazon_dms/models/enums/x_amz_target_modify_conversion_configuration.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dms/core/results.py)&#91;None, [ModifyConversionConfigurationErrorBody](amazon_dms/errors/modify_conversion_configuration_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ModifyConversionConfigurationErrorBody](amazon_dms/errors/modify_conversion_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_dms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def move_replication_task2(x_amz_target: XAmzTargetMoveReplicationTaskOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, MoveReplicationTask2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Moves a replication task from its current replication instance to a different target replication instance using the specified parameters. The target replication instance must be created with the same or later DMS version as the current replication instance.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.move_replication_task2(
    XAmzTargetMoveReplicationTask.AMAZON_DM_SV20160101_MOVE_REPLICATION_TASK
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type MoveReplicationTask2ErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.move_replication_task2(
    XAmzTargetMoveReplicationTask.AMAZON_DM_SV20160101_MOVE_REPLICATION_TASK
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type MoveReplicationTask2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetMoveReplicationTaskOrStr](amazon_dms/models/enums/x_amz_target_move_replication_task.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dms/core/results.py)&#91;None, [MoveReplicationTask2ErrorBody](amazon_dms/errors/move_replication_task2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[MoveReplicationTask2ErrorBody](amazon_dms/errors/move_replication_task2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_dms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def reboot_replication_instance2(x_amz_target: XAmzTargetRebootReplicationInstanceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RebootReplicationInstance2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Reboots a replication instance. Rebooting results in a momentary outage, until the replication instance becomes available again.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.reboot_replication_instance2(
    XAmzTargetRebootReplicationInstance.AMAZON_DM_SV20160101_REBOOT_REPLICATION_INSTANCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RebootReplicationInstance2ErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.reboot_replication_instance2(
    XAmzTargetRebootReplicationInstance.AMAZON_DM_SV20160101_REBOOT_REPLICATION_INSTANCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RebootReplicationInstance2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetRebootReplicationInstanceOrStr](amazon_dms/models/enums/x_amz_target_reboot_replication_instance.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dms/core/results.py)&#91;None, [RebootReplicationInstance2ErrorBody](amazon_dms/errors/reboot_replication_instance2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RebootReplicationInstance2ErrorBody](amazon_dms/errors/reboot_replication_instance2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_dms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def refresh_schemas2(x_amz_target: XAmzTargetRefreshSchemasOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RefreshSchemas2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Populates the schema for the specified endpoint. This is an asynchronous operation and can take several minutes. You can check the status of this operation by calling the DescribeRefreshSchemasStatus operation.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.refresh_schemas2(
    XAmzTargetRefreshSchemas.AMAZON_DM_SV20160101_REFRESH_SCHEMAS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RefreshSchemas2ErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.refresh_schemas2(
    XAmzTargetRefreshSchemas.AMAZON_DM_SV20160101_REFRESH_SCHEMAS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RefreshSchemas2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetRefreshSchemasOrStr](amazon_dms/models/enums/x_amz_target_refresh_schemas.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dms/core/results.py)&#91;None, [RefreshSchemas2ErrorBody](amazon_dms/errors/refresh_schemas2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RefreshSchemas2ErrorBody](amazon_dms/errors/refresh_schemas2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_dms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def reload_replication_tables(x_amz_target: XAmzTargetReloadReplicationTablesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ReloadReplicationTablesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Reloads the target database table with the source data for a given DMS Serverless replication configuration. You can only use this operation with a task in the RUNNING state, otherwise the service will throw an InvalidResourceStateFault exception.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.reload_replication_tables(
    XAmzTargetReloadReplicationTables.AMAZON_DM_SV20160101_RELOAD_REPLICATION_TABLES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ReloadReplicationTablesErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.reload_replication_tables(
    XAmzTargetReloadReplicationTables.AMAZON_DM_SV20160101_RELOAD_REPLICATION_TABLES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ReloadReplicationTablesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetReloadReplicationTablesOrStr](amazon_dms/models/enums/x_amz_target_reload_replication_tables.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dms/core/results.py)&#91;None, [ReloadReplicationTablesErrorBody](amazon_dms/errors/reload_replication_tables_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ReloadReplicationTablesErrorBody](amazon_dms/errors/reload_replication_tables_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_dms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def reload_tables2(x_amz_target: XAmzTargetReloadTablesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ReloadTables2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Reloads the target database table with the source data. You can only use this operation with a task in the RUNNING state, otherwise the service will throw an InvalidResourceStateFault exception.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.reload_tables2(XAmzTargetReloadTables.AMAZON_DM_SV20160101_RELOAD_TABLES)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ReloadTables2ErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.reload_tables2(
    XAmzTargetReloadTables.AMAZON_DM_SV20160101_RELOAD_TABLES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ReloadTables2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetReloadTablesOrStr](amazon_dms/models/enums/x_amz_target_reload_tables.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dms/core/results.py)&#91;None, [ReloadTables2ErrorBody](amazon_dms/errors/reload_tables2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ReloadTables2ErrorBody](amazon_dms/errors/reload_tables2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_dms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_extension_pack_association(x_amz_target: XAmzTargetStartExtensionPackAssociationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, StartExtensionPackAssociationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Queues the installation of the extension pack on your target database. If other requests created by Start* operations are already in the migration project's queue, the installation begins after they complete. This operation requires a non-virtual target data provider. If the extension pack already exists, the operation reinstalls it. To ensure compatibility, reconvert your database objects if the version has changed since your last conversion. For more information, see Using extension packs in DMS Schema Conversion. To check the status of the request, call DescribeExtensionPackAssociations using the returned RequestIdentifier as a filter. Required permissions: dms:AssociateExtensionPack. For more information, see Actions, resources, and condition keys for Database Migration Service.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.start_extension_pack_association(
    XAmzTargetStartExtensionPackAssociation.AMAZON_DM_SV20160101_START_EXTENSION_PACK_ASSOCIATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartExtensionPackAssociationErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.start_extension_pack_association(
    XAmzTargetStartExtensionPackAssociation.AMAZON_DM_SV20160101_START_EXTENSION_PACK_ASSOCIATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartExtensionPackAssociationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetStartExtensionPackAssociationOrStr](amazon_dms/models/enums/x_amz_target_start_extension_pack_association.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dms/core/results.py)&#91;None, [StartExtensionPackAssociationErrorBody](amazon_dms/errors/start_extension_pack_association_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[StartExtensionPackAssociationErrorBody](amazon_dms/errors/start_extension_pack_association_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_dms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_metadata_model_export_as_script(x_amz_target: XAmzTargetStartMetadataModelExportAsScriptOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, StartMetadataModelExportAsScriptErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Queues an export of metadata models (database objects such as tables, views, and procedures) as a data definition language (DDL) script. The script is stored as a ZIP archive in the Amazon S3 bucket associated with the migration project. If other requests created by Start* operations are already in the migration project's queue, the export begins after they complete. When exporting from the target metadata tree, the export applies only to metadata models created by conversion. Metadata models imported from the database are skipped. To check the status of the export request, call DescribeMetadataModelExportsAsScript using the returned RequestIdentifier as a filter. Required permissions: dms:StartMetadataModelExportAsScripts. For more information, see Actions, resources, and condition keys for Database Migration Service.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.start_metadata_model_export_as_script(
    XAmzTargetStartMetadataModelExportAsScript.AMAZON_DM_SV20160101_START_METADATA_MODEL_EXPORT_AS_SCRIPT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartMetadataModelExportAsScriptErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.start_metadata_model_export_as_script(
    XAmzTargetStartMetadataModelExportAsScript.AMAZON_DM_SV20160101_START_METADATA_MODEL_EXPORT_AS_SCRIPT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartMetadataModelExportAsScriptErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetStartMetadataModelExportAsScriptOrStr](amazon_dms/models/enums/x_amz_target_start_metadata_model_export_as_script.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dms/core/results.py)&#91;None, [StartMetadataModelExportAsScriptErrorBody](amazon_dms/errors/start_metadata_model_export_as_script_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[StartMetadataModelExportAsScriptErrorBody](amazon_dms/errors/start_metadata_model_export_as_script_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_dms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_metadata_model_export_to_target(x_amz_target: XAmzTargetStartMetadataModelExportToTargetOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, StartMetadataModelExportToTargetErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Queues an export of the selected converted metadata models (database objects such as tables, views, and procedures) to your target database. If other requests created by Start* operations are already in the migration project's queue, the export begins after they complete. This operation requires a non-virtual target data provider. The export applies only metadata models created by conversion. Metadata models imported from the database are skipped. If objects with the same name already exist on the target database, the export overwrites them. The operation installs the extension pack on the target database. For more information, see Using extension packs in DMS Schema Conversion. To check the status of the export request, call DescribeMetadataModelExportsToTarget using the returned RequestIdentifier as a filter. Required permissions: dms:StartMetadataModelExportToTarget. For more information, see Actions, resources, and condition keys for Database Migration Service.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.start_metadata_model_export_to_target(
    XAmzTargetStartMetadataModelExportToTarget.AMAZON_DM_SV20160101_START_METADATA_MODEL_EXPORT_TO_TARGET
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartMetadataModelExportToTargetErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.start_metadata_model_export_to_target(
    XAmzTargetStartMetadataModelExportToTarget.AMAZON_DM_SV20160101_START_METADATA_MODEL_EXPORT_TO_TARGET
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartMetadataModelExportToTargetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetStartMetadataModelExportToTargetOrStr](amazon_dms/models/enums/x_amz_target_start_metadata_model_export_to_target.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dms/core/results.py)&#91;None, [StartMetadataModelExportToTargetErrorBody](amazon_dms/errors/start_metadata_model_export_to_target_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[StartMetadataModelExportToTargetErrorBody](amazon_dms/errors/start_metadata_model_export_to_target_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_dms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_metadata_model_import(x_amz_target: XAmzTargetStartMetadataModelImportOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, StartMetadataModelImportErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Queues an import of metadata models (database objects such as tables, views, and procedures) from your data provider into the metadata tree. If other requests created by Start* operations are already in the migration project's queue, the import begins after they complete. To check the status of the import request, call DescribeMetadataModelImports using the returned RequestIdentifier as a filter. Required permissions: dms:StartMetadataModelImport. For more information, see Actions, resources, and condition keys for Database Migration Service.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.start_metadata_model_import(
    XAmzTargetStartMetadataModelImport.AMAZON_DM_SV20160101_START_METADATA_MODEL_IMPORT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartMetadataModelImportErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.start_metadata_model_import(
    XAmzTargetStartMetadataModelImport.AMAZON_DM_SV20160101_START_METADATA_MODEL_IMPORT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartMetadataModelImportErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetStartMetadataModelImportOrStr](amazon_dms/models/enums/x_amz_target_start_metadata_model_import.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dms/core/results.py)&#91;None, [StartMetadataModelImportErrorBody](amazon_dms/errors/start_metadata_model_import_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[StartMetadataModelImportErrorBody](amazon_dms/errors/start_metadata_model_import_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_dms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## ReplicationApi

> Source: [ReplicationApi](amazon_dms/apis/replication_api.py)

<details>
<summary><code>def describe_replications(x_amz_target: XAmzTargetAwsDatabaseMigrationServiceReplicationApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeReplicationsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Provides details on replication progress by returning status information for one or more provisioned DMS Serverless replications.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.replication_api.with_raw_response.describe_replications(
    XAmzTargetAwsDatabaseMigrationServiceReplicationApi.AMAZON_DM_SV20160101_DESCRIBE_REPLICATIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeReplicationsErrorBody
```

**Async**

```python
result = await async_client.replication_api.with_raw_response.describe_replications(
    XAmzTargetAwsDatabaseMigrationServiceReplicationApi.AMAZON_DM_SV20160101_DESCRIBE_REPLICATIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeReplicationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsDatabaseMigrationServiceReplicationApiOrStr](amazon_dms/models/enums/x_amz_target_aws_database_migration_service_replication_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dms/core/results.py)&#91;None, [DescribeReplicationsErrorBody](amazon_dms/errors/describe_replications_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeReplicationsErrorBody](amazon_dms/errors/describe_replications_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_dms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_replication(x_amz_target: XAmzTargetStartReplicationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, StartReplicationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

For a given DMS Serverless replication configuration, DMS connects to the source endpoint and collects the metadata to analyze the replication workload. Using this metadata, DMS then computes and provisions the required capacity and starts replicating to the target endpoint using the server resources that DMS has provisioned for the DMS Serverless replication.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.replication_api.with_raw_response.start_replication(
    XAmzTargetStartReplication.AMAZON_DM_SV20160101_START_REPLICATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartReplicationErrorBody
```

**Async**

```python
result = await async_client.replication_api.with_raw_response.start_replication(
    XAmzTargetStartReplication.AMAZON_DM_SV20160101_START_REPLICATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartReplicationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetStartReplicationOrStr](amazon_dms/models/enums/x_amz_target_start_replication.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dms/core/results.py)&#91;None, [StartReplicationErrorBody](amazon_dms/errors/start_replication_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[StartReplicationErrorBody](amazon_dms/errors/start_replication_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_dms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def stop_replication(x_amz_target: XAmzTargetStopReplicationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, StopReplicationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

For a given DMS Serverless replication configuration, DMS stops any and all ongoing DMS Serverless replications. This command doesn't deprovision the stopped replications.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.replication_api.with_raw_response.stop_replication(
    XAmzTargetStopReplication.AMAZON_DM_SV20160101_STOP_REPLICATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StopReplicationErrorBody
```

**Async**

```python
result = await async_client.replication_api.with_raw_response.stop_replication(
    XAmzTargetStopReplication.AMAZON_DM_SV20160101_STOP_REPLICATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StopReplicationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetStopReplicationOrStr](amazon_dms/models/enums/x_amz_target_stop_replication.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dms/core/results.py)&#91;None, [StopReplicationErrorBody](amazon_dms/errors/stop_replication_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[StopReplicationErrorBody](amazon_dms/errors/stop_replication_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_dms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## ReplicationConfigApi

> Source: [ReplicationConfigApi](amazon_dms/apis/replication_config_api.py)

<details>
<summary><code>def create_replication_config(x_amz_target: XAmzTargetAwsDatabaseMigrationServiceReplicationConfigApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateReplicationConfigErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a configuration that you can later provide to configure and start an DMS Serverless replication. You can also provide options to validate the configuration inputs before you start the replication.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.replication_config_api.with_raw_response.create_replication_config(
    XAmzTargetAwsDatabaseMigrationServiceReplicationConfigApi.AMAZON_DM_SV20160101_CREATE_REPLICATION_CONFIG
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateReplicationConfigErrorBody
```

**Async**

```python
result = await async_client.replication_config_api.with_raw_response.create_replication_config(
    XAmzTargetAwsDatabaseMigrationServiceReplicationConfigApi.AMAZON_DM_SV20160101_CREATE_REPLICATION_CONFIG
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateReplicationConfigErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsDatabaseMigrationServiceReplicationConfigApiOrStr](amazon_dms/models/enums/x_amz_target_aws_database_migration_service_replication_config_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dms/core/results.py)&#91;None, [CreateReplicationConfigErrorBody](amazon_dms/errors/create_replication_config_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateReplicationConfigErrorBody](amazon_dms/errors/create_replication_config_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_dms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_replication_config(x_amz_target: XAmzTargetDeleteReplicationConfigOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteReplicationConfigErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes an DMS Serverless replication configuration. This effectively deprovisions any and all replications that use this configuration. You can't delete the configuration for an DMS Serverless replication that is ongoing. You can delete the configuration when the replication is in a non-RUNNING and non-STARTING state.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.replication_config_api.with_raw_response.delete_replication_config(
    XAmzTargetDeleteReplicationConfig.AMAZON_DM_SV20160101_DELETE_REPLICATION_CONFIG
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteReplicationConfigErrorBody
```

**Async**

```python
result = await async_client.replication_config_api.with_raw_response.delete_replication_config(
    XAmzTargetDeleteReplicationConfig.AMAZON_DM_SV20160101_DELETE_REPLICATION_CONFIG
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteReplicationConfigErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteReplicationConfigOrStr](amazon_dms/models/enums/x_amz_target_delete_replication_config.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dms/core/results.py)&#91;None, [DeleteReplicationConfigErrorBody](amazon_dms/errors/delete_replication_config_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteReplicationConfigErrorBody](amazon_dms/errors/delete_replication_config_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_dms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_replication_configs(x_amz_target: XAmzTargetDescribeReplicationConfigsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeReplicationConfigsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns one or more existing DMS Serverless replication configurations as a list of structures.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.replication_config_api.with_raw_response.describe_replication_configs(
    XAmzTargetDescribeReplicationConfigs.AMAZON_DM_SV20160101_DESCRIBE_REPLICATION_CONFIGS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeReplicationConfigsErrorBody
```

**Async**

```python
result = await async_client.replication_config_api.with_raw_response.describe_replication_configs(
    XAmzTargetDescribeReplicationConfigs.AMAZON_DM_SV20160101_DESCRIBE_REPLICATION_CONFIGS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeReplicationConfigsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeReplicationConfigsOrStr](amazon_dms/models/enums/x_amz_target_describe_replication_configs.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dms/core/results.py)&#91;None, [DescribeReplicationConfigsErrorBody](amazon_dms/errors/describe_replication_configs_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeReplicationConfigsErrorBody](amazon_dms/errors/describe_replication_configs_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_dms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def modify_replication_config(x_amz_target: XAmzTargetModifyReplicationConfigOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ModifyReplicationConfigErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Modifies an existing DMS Serverless replication configuration that you can use to start a replication. This command includes input validation and logic to check the state of any replication that uses this configuration. You can only modify a replication configuration before any replication that uses it has started. As soon as you have initially started a replication with a given configuiration, you can't modify that configuration, even if you stop it. Other run statuses that allow you to run this command include FAILED and CREATED. A provisioning state that allows you to run this command is FAILED_PROVISION.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.replication_config_api.with_raw_response.modify_replication_config(
    XAmzTargetModifyReplicationConfig.AMAZON_DM_SV20160101_MODIFY_REPLICATION_CONFIG
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ModifyReplicationConfigErrorBody
```

**Async**

```python
result = await async_client.replication_config_api.with_raw_response.modify_replication_config(
    XAmzTargetModifyReplicationConfig.AMAZON_DM_SV20160101_MODIFY_REPLICATION_CONFIG
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ModifyReplicationConfigErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetModifyReplicationConfigOrStr](amazon_dms/models/enums/x_amz_target_modify_replication_config.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dms/core/results.py)&#91;None, [ModifyReplicationConfigErrorBody](amazon_dms/errors/modify_replication_config_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ModifyReplicationConfigErrorBody](amazon_dms/errors/modify_replication_config_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_dms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## ReplicationInstances

> Source: [ReplicationInstances](amazon_dms/apis/replication_instances.py)

<details>
<summary><code>def create_replication_instance2(x_amz_target: XAmzTargetCreateReplicationInstanceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateReplicationInstance2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates the replication instance using the specified parameters. DMS requires that your account have certain roles with appropriate permissions before you can create a replication instance. For information on the required roles, see Creating the IAM Roles to Use With the CLI and DMS API. For information on the required permissions, see IAM Permissions Needed to Use DMS. If you don't specify a version when creating a replication instance, DMS will create the instance using the default engine version. For information about the default engine version, see Release Notes.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.replication_instances.with_raw_response.create_replication_instance2(
    XAmzTargetCreateReplicationInstance.AMAZON_DM_SV20160101_CREATE_REPLICATION_INSTANCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateReplicationInstance2ErrorBody
```

**Async**

```python
result = await async_client.replication_instances.with_raw_response.create_replication_instance2(
    XAmzTargetCreateReplicationInstance.AMAZON_DM_SV20160101_CREATE_REPLICATION_INSTANCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateReplicationInstance2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetCreateReplicationInstanceOrStr](amazon_dms/models/enums/x_amz_target_create_replication_instance.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dms/core/results.py)&#91;None, [CreateReplicationInstance2ErrorBody](amazon_dms/errors/create_replication_instance2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateReplicationInstance2ErrorBody](amazon_dms/errors/create_replication_instance2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_dms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_replication_instance2(x_amz_target: XAmzTargetDeleteReplicationInstanceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteReplicationInstance2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the specified replication instance. You must delete any migration tasks that are associated with the replication instance before you can delete it.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.replication_instances.with_raw_response.delete_replication_instance2(
    XAmzTargetDeleteReplicationInstance.AMAZON_DM_SV20160101_DELETE_REPLICATION_INSTANCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteReplicationInstance2ErrorBody
```

**Async**

```python
result = await async_client.replication_instances.with_raw_response.delete_replication_instance2(
    XAmzTargetDeleteReplicationInstance.AMAZON_DM_SV20160101_DELETE_REPLICATION_INSTANCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteReplicationInstance2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteReplicationInstanceOrStr](amazon_dms/models/enums/x_amz_target_delete_replication_instance.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dms/core/results.py)&#91;None, [DeleteReplicationInstance2ErrorBody](amazon_dms/errors/delete_replication_instance2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteReplicationInstance2ErrorBody](amazon_dms/errors/delete_replication_instance2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_dms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_replication_instances2(x_amz_target: XAmzTargetDescribeReplicationInstancesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeReplicationInstances2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about replication instances for your account in the current region.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.replication_instances.with_raw_response.describe_replication_instances2(
    XAmzTargetDescribeReplicationInstances.AMAZON_DM_SV20160101_DESCRIBE_REPLICATION_INSTANCES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeReplicationInstances2ErrorBody
```

**Async**

```python
result = await async_client.replication_instances.with_raw_response.describe_replication_instances2(
    XAmzTargetDescribeReplicationInstances.AMAZON_DM_SV20160101_DESCRIBE_REPLICATION_INSTANCES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeReplicationInstances2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeReplicationInstancesOrStr](amazon_dms/models/enums/x_amz_target_describe_replication_instances.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dms/core/results.py)&#91;None, [DescribeReplicationInstances2ErrorBody](amazon_dms/errors/describe_replication_instances2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeReplicationInstances2ErrorBody](amazon_dms/errors/describe_replication_instances2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_dms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def modify_replication_instance2(x_amz_target: XAmzTargetModifyReplicationInstanceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ModifyReplicationInstance2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Modifies the replication instance to apply new settings. You can change one or more parameters by specifying these parameters and the new values in the request. Some settings are applied during the maintenance window.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.replication_instances.with_raw_response.modify_replication_instance2(
    XAmzTargetModifyReplicationInstance.AMAZON_DM_SV20160101_MODIFY_REPLICATION_INSTANCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ModifyReplicationInstance2ErrorBody
```

**Async**

```python
result = await async_client.replication_instances.with_raw_response.modify_replication_instance2(
    XAmzTargetModifyReplicationInstance.AMAZON_DM_SV20160101_MODIFY_REPLICATION_INSTANCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ModifyReplicationInstance2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetModifyReplicationInstanceOrStr](amazon_dms/models/enums/x_amz_target_modify_replication_instance.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dms/core/results.py)&#91;None, [ModifyReplicationInstance2ErrorBody](amazon_dms/errors/modify_replication_instance2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ModifyReplicationInstance2ErrorBody](amazon_dms/errors/modify_replication_instance2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_dms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## ReplicationTasks

> Source: [ReplicationTasks](amazon_dms/apis/replication_tasks.py)

<details>
<summary><code>def create_replication_task2(x_amz_target: XAmzTargetCreateReplicationTaskOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateReplicationTask2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a replication task using the specified parameters.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.replication_tasks.with_raw_response.create_replication_task2(
    XAmzTargetCreateReplicationTask.AMAZON_DM_SV20160101_CREATE_REPLICATION_TASK
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateReplicationTask2ErrorBody
```

**Async**

```python
result = await async_client.replication_tasks.with_raw_response.create_replication_task2(
    XAmzTargetCreateReplicationTask.AMAZON_DM_SV20160101_CREATE_REPLICATION_TASK
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateReplicationTask2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetCreateReplicationTaskOrStr](amazon_dms/models/enums/x_amz_target_create_replication_task.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dms/core/results.py)&#91;None, [CreateReplicationTask2ErrorBody](amazon_dms/errors/create_replication_task2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateReplicationTask2ErrorBody](amazon_dms/errors/create_replication_task2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_dms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_replication_task2(x_amz_target: XAmzTargetDeleteReplicationTaskOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteReplicationTask2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the specified replication task.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.replication_tasks.with_raw_response.delete_replication_task2(
    XAmzTargetDeleteReplicationTask.AMAZON_DM_SV20160101_DELETE_REPLICATION_TASK
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteReplicationTask2ErrorBody
```

**Async**

```python
result = await async_client.replication_tasks.with_raw_response.delete_replication_task2(
    XAmzTargetDeleteReplicationTask.AMAZON_DM_SV20160101_DELETE_REPLICATION_TASK
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteReplicationTask2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteReplicationTaskOrStr](amazon_dms/models/enums/x_amz_target_delete_replication_task.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dms/core/results.py)&#91;None, [DeleteReplicationTask2ErrorBody](amazon_dms/errors/delete_replication_task2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteReplicationTask2ErrorBody](amazon_dms/errors/delete_replication_task2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_dms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_replication_tasks2(x_amz_target: XAmzTargetDescribeReplicationTasksOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeReplicationTasks2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about replication tasks for your account in the current region.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.replication_tasks.with_raw_response.describe_replication_tasks2(
    XAmzTargetDescribeReplicationTasks.AMAZON_DM_SV20160101_DESCRIBE_REPLICATION_TASKS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeReplicationTasks2ErrorBody
```

**Async**

```python
result = await async_client.replication_tasks.with_raw_response.describe_replication_tasks2(
    XAmzTargetDescribeReplicationTasks.AMAZON_DM_SV20160101_DESCRIBE_REPLICATION_TASKS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeReplicationTasks2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeReplicationTasksOrStr](amazon_dms/models/enums/x_amz_target_describe_replication_tasks.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dms/core/results.py)&#91;None, [DescribeReplicationTasks2ErrorBody](amazon_dms/errors/describe_replication_tasks2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeReplicationTasks2ErrorBody](amazon_dms/errors/describe_replication_tasks2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_dms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def modify_replication_task2(x_amz_target: XAmzTargetModifyReplicationTaskOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ModifyReplicationTask2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Modifies the specified replication task. You can't modify the task endpoints. The task must be stopped before you can modify it. For more information about DMS tasks, see Working with Migration Tasks in the Database Migration Service User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.replication_tasks.with_raw_response.modify_replication_task2(
    XAmzTargetModifyReplicationTask.AMAZON_DM_SV20160101_MODIFY_REPLICATION_TASK
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ModifyReplicationTask2ErrorBody
```

**Async**

```python
result = await async_client.replication_tasks.with_raw_response.modify_replication_task2(
    XAmzTargetModifyReplicationTask.AMAZON_DM_SV20160101_MODIFY_REPLICATION_TASK
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ModifyReplicationTask2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetModifyReplicationTaskOrStr](amazon_dms/models/enums/x_amz_target_modify_replication_task.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dms/core/results.py)&#91;None, [ModifyReplicationTask2ErrorBody](amazon_dms/errors/modify_replication_task2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ModifyReplicationTask2ErrorBody](amazon_dms/errors/modify_replication_task2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_dms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_replication_task2(x_amz_target: XAmzTargetStartReplicationTaskOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, StartReplicationTask2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Starts the replication task. For more information about DMS tasks, see Working with Migration Tasks in the Database Migration Service User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.replication_tasks.with_raw_response.start_replication_task2(
    XAmzTargetStartReplicationTask.AMAZON_DM_SV20160101_START_REPLICATION_TASK
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartReplicationTask2ErrorBody
```

**Async**

```python
result = await async_client.replication_tasks.with_raw_response.start_replication_task2(
    XAmzTargetStartReplicationTask.AMAZON_DM_SV20160101_START_REPLICATION_TASK
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartReplicationTask2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetStartReplicationTaskOrStr](amazon_dms/models/enums/x_amz_target_start_replication_task.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dms/core/results.py)&#91;None, [StartReplicationTask2ErrorBody](amazon_dms/errors/start_replication_task2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[StartReplicationTask2ErrorBody](amazon_dms/errors/start_replication_task2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_dms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def stop_replication_task2(x_amz_target: XAmzTargetStopReplicationTaskOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, StopReplicationTask2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Stops the replication task.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.replication_tasks.with_raw_response.stop_replication_task2(
    XAmzTargetStopReplicationTask.AMAZON_DM_SV20160101_STOP_REPLICATION_TASK
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StopReplicationTask2ErrorBody
```

**Async**

```python
result = await async_client.replication_tasks.with_raw_response.stop_replication_task2(
    XAmzTargetStopReplicationTask.AMAZON_DM_SV20160101_STOP_REPLICATION_TASK
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StopReplicationTask2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetStopReplicationTaskOrStr](amazon_dms/models/enums/x_amz_target_stop_replication_task.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dms/core/results.py)&#91;None, [StopReplicationTask2ErrorBody](amazon_dms/errors/stop_replication_task2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[StopReplicationTask2ErrorBody](amazon_dms/errors/stop_replication_task2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_dms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

