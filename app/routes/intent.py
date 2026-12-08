from app.core.audit_logger import initialize_audit_db, get_audit_logs
from fastapi import APIRouter, HTTPException

from app.core.interpreter import interpret_intent
from app.core.schemas import IntentAnalysis, IntentRequest
from app.core.workflow_planner import plan_workflow
from app.core.permission_engine import validate_permissions
from app.core.approval_engine import execute_with_approval

router = APIRouter()


@router.post("/interpret", response_model=IntentAnalysis)
def analyze_user_intent(request: IntentRequest):
    # Convert natural language into structured intent
    result = interpret_intent(request.text)
    return result


@router.post("/execute")
def execute_user_workflow(request: IntentRequest):

    # Step 1: Understand the user's request
    intent = interpret_intent(request.text)

    if intent.needs_clarification:
        return {
            "success": False,
            "status": "clarification_required",
            "message": intent.clarification_question,
            "intent": intent.model_dump(),
        }

    # Step 2: Generate a workflow plan using BFS
    plan = plan_workflow(intent.intent_type)

    if not plan["success"]:
        return {
            "success": False,
            "status": "planning_failed",
            "message": plan["message"],
            "intent": intent.model_dump(),
        }

    actions = plan["steps"]

    # Step 3: Validate permissions on the backend
    # Demo role is fixed to user; do not trust a client-supplied role.
    user_role = "user"

    permissions = validate_permissions(
        actions,
        user_role=user_role,
    )

    if not permissions["success"]:
        return {
            "success": False,
            "status": "permission_denied",
            "permissions": permissions,
        }

    # Step 4: Execute through the approval and audit system
    result = execute_with_approval(
        actions=actions,
        permissions=permissions,
        context={
            "entities": intent.entities,
            "constraints": intent.constraints,
        },
        approval_decisions={},
        user_role=user_role,
    )

    # Step 5: Return the complete workflow result
    return {
        "success": result.get("success", False),
        "status": result.get("status", "unknown"),
        "intent": intent.model_dump(),
        "plan": plan,
        "permissions": permissions,
        "execution": result,
    }
@router.get("/audit-logs")
def read_audit_logs():
    initialize_audit_db()
    logs = get_audit_logs()

    return {
        "success": True,
        "count": len(logs),
        "audit_logs": logs,
    }    