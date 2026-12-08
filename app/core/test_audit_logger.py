
from app.core.audit_logger import (
    initialize_audit_db,
    log_event,
    get_audit_logs,
)


# Step 1: Initialize database
print("\nSTEP 1: INITIALIZING DATABASE")

initialize_audit_db()

print("Database initialized successfully!")


# Step 2: Create a workflow ID
workflow_id = "test-workflow-001"

print("\nSTEP 2: SAVING AUDIT EVENTS")


# Step 3: Log workflow events
log_event(
    workflow_id=workflow_id,
    user_role="admin",
    action="search_products",
    event="workflow_execution",
    status="completed",
    details={"message": "Products searched successfully"},
)

log_event(
    workflow_id=workflow_id,
    user_role="admin",
    action="export_report",
    event="human_approval",
    status="approved",
    details={"approved_by": "admin"},
)

print("Audit events saved successfully!")


# Step 4: Retrieve workflow logs
print("\nSTEP 3: RETRIEVING AUDIT LOGS")

logs = get_audit_logs(workflow_id)

for log in logs:
    print(log)


# Step 5: Display summary
print("\nSTEP 4: AUDIT SUMMARY")

print("Total audit events:", len(logs))
print("Database test completed!")
