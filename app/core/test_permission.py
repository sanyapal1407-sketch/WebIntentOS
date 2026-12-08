
from app.core.permission_engine import check_permission


# Test different user roles and actions

test_cases = [
    ("viewer", "view_report"),
    ("viewer", "export_report"),
    ("analyst", "generate_report"),
    ("analyst", "export_report"),
    ("admin", "export_report"),
    ("admin", "check_payment")
]

for role, action in test_cases:

    result = check_permission(role, action)

    print("\nRole:", role)
    print("Action:", action)
    print("Result:", result)
