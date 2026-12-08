
from app.core.permission_engine import validate_permissions
from app.core.approval_engine import execute_with_approval


actions = [
    "search_products",
    "collect_product_details",
    "compare_products",
    "generate_report",
    "export_report",
]

# Validate permissions for an admin user
permissions = validate_permissions(
    actions,
    user_role="admin"
)

print("\nPERMISSION RESULT:")
print(permissions)


# TEST 1: No human approval
print("\nTEST 1: WITHOUT HUMAN APPROVAL")

result = execute_with_approval(
    actions=actions,
    permissions=permissions
)

print(result)


# TEST 2: Human approves
print("\nTEST 2: HUMAN APPROVES")

result = execute_with_approval(
    actions=actions,
    permissions=permissions,
    approval_decisions={
        "export_report": True
    }
)

print(result)


# TEST 3: Human rejects
print("\nTEST 3: HUMAN REJECTS")

result = execute_with_approval(
    actions=actions,
    permissions=permissions,
    approval_decisions={
        "export_report": False
    }
)

print(result)
