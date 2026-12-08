
from app.core.execution_engine import execute_workflow
from app.core.permission_engine import validate_permissions

# Define workflow actions
actions = [
    "search_products",
    "collect_product_details",
    "compare_products",
    "generate_report",
    "export_report"
]

# Step 1: Check permissions
permissions = validate_permissions(
    actions,
    user_role="viewer"
)

print("\nPERMISSION RESULT:")
print(permissions)

# Step 2: Execute workflow
result = execute_workflow(
    actions,
    context={},
    permissions=permissions
)

print("\nEXECUTION RESULT:")
print(result)

# Step 3: Display execution summary
print("\nEXECUTION SUMMARY:")
print("Success:", result["success"])
print("Message:", result["message"])
print("Total Steps:", result.get("total_steps", 0))

for step in result["execution_log"]:
    print(
        step["action"],
        "->",
        step["status"]
    )
