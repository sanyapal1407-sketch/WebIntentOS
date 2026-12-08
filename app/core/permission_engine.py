
from app.core.action_registry import get_action


def validate_permissions(actions, user_role="user"):

    approved_steps = []
    blocked_steps = []
    approval_required = []

    for action_name in actions:

        action = get_action(action_name)

        if action is None:
            blocked_steps.append({
                "action": action_name,
                "reason": "Unknown action"
            })
            continue

        permission = action["permission"]
        risk = action["risk"]

        if permission == "admin" and user_role != "admin":
            blocked_steps.append({
                "action": action_name,
                "reason": "Admin permission required"
            })
            continue

        if risk == "high":
            approval_required.append(action_name)
            continue

        approved_steps.append(action_name)

    return {
        "success": len(blocked_steps) == 0,
        "approved_steps": approved_steps,
        "approval_required": approval_required,
        "blocked_steps": blocked_steps
    }
