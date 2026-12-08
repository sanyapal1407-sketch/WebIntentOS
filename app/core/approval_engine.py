
import uuid

from app.core.execution_engine import execute_workflow
from app.core.audit_logger import initialize_audit_db, log_event


def execute_with_approval(
    actions,
    permissions,
    context=None,
    approval_decisions=None,
    user_role="admin"
):
    if context is None:
        context = {}

    if approval_decisions is None:
        approval_decisions = {}

    permissions = permissions or {}

    # Generate a unique ID for this workflow
    workflow_id = str(uuid.uuid4())

    # Initialize the audit database
    initialize_audit_db()

    # Step 1: Check blocked actions
    blocked = permissions.get("blocked_steps", [])

    if blocked:
        for item in blocked:
            log_event(
                workflow_id,
                user_role,
                item["action"],
                "permission_check",
                "blocked",
                {"reason": item["reason"]}
            )

        return {
            "success": False,
            "status": "blocked",
            "message": "Workflow contains blocked actions",
            "blocked_steps": blocked,
            "workflow_id": workflow_id
        }

    approved_steps = permissions.get("approved_steps", [])
    approval_required = permissions.get("approval_required", [])

    # Step 2: Check high-risk actions
    for action_name in approval_required:

        if action_name not in approval_decisions:
            log_event(
                workflow_id,
                user_role,
                action_name,
                "human_approval",
                "pending",
                {"message": "Waiting for human approval"}
            )

            return {
                "success": False,
                "status": "pending_approval",
                "message": f"Human approval required for: {action_name}",
                "action": action_name,
                "workflow_id": workflow_id
            }

        if approval_decisions[action_name] is not True:
            log_event(
                workflow_id,
                user_role,
                action_name,
                "human_approval",
                "rejected",
                {"message": "Human rejected the action"}
            )

            return {
                "success": False,
                "status": "rejected",
                "message": f"Human rejected: {action_name}",
                "action": action_name,
                "workflow_id": workflow_id
            }

    # Step 3: Verify requested actions
    allowed_actions = approved_steps + approval_required

    for action_name in actions:
        if action_name not in allowed_actions:
            log_event(
                workflow_id,
                user_role,
                action_name,
                "permission_check",
                "unauthorized",
                {"message": "Action is not authorized"}
            )

            return {
                "success": False,
                "status": "unauthorized",
                "message": f"Action is not authorized: {action_name}",
                "workflow_id": workflow_id
            }

    # Step 4: Record approved high-risk actions
    for action_name in approval_required:
        log_event(
            workflow_id,
            user_role,
            action_name,
            "human_approval",
            "approved",
            {"message": "Human approved the action"}
        )

    # Step 5: Prepare permissions for execution
    updated_permissions = {
        "success": True,
        "approved_steps": approved_steps + approval_required,
        "approval_required": [],
        "blocked_steps": []
    }

    # Step 6: Execute workflow
    result = execute_workflow(
        actions,
        context=context,
        permissions=updated_permissions
    )

    # Step 7: Record execution results
    for entry in result.get("execution_log", []):
        log_event(
            workflow_id,
            user_role,
            entry["action"],
            "workflow_execution",
            entry["status"],
            {
                "result": entry.get("result"),
                "error": entry.get("error")
            }
        )

    result["status"] = (
        "completed" if result["success"] else "failed"
    )

    result["workflow_id"] = workflow_id

    return result
