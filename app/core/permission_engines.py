# permission_engine.py

# Allowed actions mapped by user role
ROLE_PERMISSIONS = {
    "viewer": [
        "search_products",
        "collect_product_details",
        "compare_products",
        "view_report",
    ],
    "analyst": [
        "search_products",
        "collect_product_details",
        "compare_products",
        "check_payment",
        "generate_report",
        "view_report",
    ],
    "admin": [
        "search_products",
        "collect_product_details",
        "compare_products",
        "check_payment",
        "generate_report",
        "view_report",
        "export_report",
    ],
}


def check_permission(role: str, action: str):
    role = role.lower().strip()
    action = action.lower().strip()

    # Verify that the user role is recognized
    if role not in ROLE_PERMISSIONS:
        return {
            "allowed": False,
            "message": "Access denied: Unknown user role.",
        }

    # Verify that the role has permission to run the requested action
    if action not in ROLE_PERMISSIONS[role]:
        return {
            "allowed": False,
            "message": f"Access denied: {role} cannot perform {action}.",
        }

    return {
        "allowed": True,
        "message": f"Permission granted: {role} can perform {action}.",
    }