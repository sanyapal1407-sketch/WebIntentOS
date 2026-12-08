
from app.core.permission_engine import validate_permissions

actions = [
    "search_products",
    "compare_products",
    "generate_report",
    "export_report"
]

result = validate_permissions(actions)

print("Permission Result:")
print(result)
