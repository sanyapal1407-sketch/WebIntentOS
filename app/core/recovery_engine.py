
from app.core.execution_engine import ACTION_HANDLERS


def execute_with_recovery(
    actions,
    context=None,
    permissions=None,
    max_retries=2
):

    context = context or {}
    permissions = permissions or {}

    approved = permissions.get("approved_steps", [])
    blocked = permissions.get("blocked_steps", [])
    approval_required = permissions.get(
        "approval_required", []
    )

    execution_log = []

    # Security validation
    if blocked:
        return {
            "success": False,
            "message": "Blocked actions detected",
            "execution_log": execution_log,
            "context": context
        }

    if any(action not in approved for action in actions):
        return {
            "success": False,
            "message": "All actions must be approved",
            "execution_log": execution_log,
            "context": context
        }

    if any(action in approval_required for action in actions):
        return {
            "success": False,
            "message": "Human approval required",
            "execution_log": execution_log,
            "context": context
        }

    # Execute actions with automatic retries
    for action_name in actions:

        handler = ACTION_HANDLERS.get(action_name)

        if handler is None:
            return {
                "success": False,
                "message": f"Unknown action: {action_name}",
                "execution_log": execution_log,
                "context": context
            }

        success = False

        for attempt in range(1, max_retries + 2):

            try:
                result = handler(context)
                context.update(result)

                execution_log.append({
                    "action": action_name,
                    "status": "completed",
                    "attempts": attempt,
                    "result": result
                })

                success = True
                break

            except Exception as error:

                print(
                    f"{action_name} failed. "
                    f"Attempt {attempt}: {error}"
                )

        if not success:

            execution_log.append({
                "action": action_name,
                "status": "failed",
                "attempts": max_retries + 1
            })

            return {
                "success": False,
                "message": "Recovery attempts exhausted",
                "execution_log": execution_log,
                "context": context
            }

    return {
        "success": True,
        "message": "Workflow executed successfully",
        "total_steps": len(execution_log),
        "execution_log": execution_log,
        "context": context
    }
