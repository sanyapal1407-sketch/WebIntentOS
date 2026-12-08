# Registry of supported workflow actions along with their permission and risk levels
ACTIONS = {
    "search_products": {
        "description": "Search for products",
        "permission": "read",
        "risk": "low",
    },
    "collect_product_details": {
        "description": "Collect product information",
        "permission": "read",
        "risk": "low",
    },
    "compare_products": {
        "description": "Compare products",
        "permission": "read",
        "risk": "low",
    },
    "generate_report": {
        "description": "Generate a report",
        "permission": "write",
        "risk": "medium",
    },
    "check_payment": {
        "description": "Check payment status",
        "permission": "read",
        "risk": "low",
    },
    "export_report": {
        "description": "Export a report",
        "permission": "admin",
        "risk": "high",
    },
}


def get_action(action_name):
    # Look up a single action by its key
    return ACTIONS.get(action_name)


def get_all_actions():
    # Return the full registry of available actions
    return ACTIONS