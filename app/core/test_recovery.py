from app.core.execution_engine import ACTION_HANDLERS
from app.core.permission_engine import validate_permissions
from app.core.recovery_engine import execute_with_recovery
from app.core.workflow_planner import plan_workflow

# Simulate a transient failure on the first attempt to test retry logic
original_compare = ACTION_HANDLERS["compare_products"]
attempts = {"count": 0}


def unstable_compare(context):
    attempts["count"] += 1

    if attempts["count"] == 1:
        raise Exception("Temporary comparison error")

    return original_compare(context)


ACTION_HANDLERS["compare_products"] = unstable_compare

# Plan the workflow and validate permissions
plan = plan_workflow("product_comparison")
permissions = validate_permissions(plan["steps"])

# Run the workflow with retry recovery enabled
result = execute_with_recovery(
    actions=plan["steps"],
    permissions=permissions,
    max_retries=2,
)

# Output the recovery test results
print("\nRECOVERY TEST RESULT")
print("--------------------")

print("Success:", result["success"])
print("Message:", result["message"])

for step in result["execution_log"]:
    print(
        step["action"],
        "->",
        step["status"],
        "Attempts:",
        step["attempts"],
    )

print("\nBest Performer:")
print(result["context"].get("best_performer"))