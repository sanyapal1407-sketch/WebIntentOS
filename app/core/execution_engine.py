from datetime import datetime
import json
from pathlib import Path

# Mock product dataset used for local workflow testing
SAMPLE_PRODUCTS = [
    {
        "name": "Laptop A",
        "price": 45000,
        "performance": 75,
    },
    {
        "name": "Laptop B",
        "price": 55000,
        "performance": 90,
    },
    {
        "name": "Laptop C",
        "price": 40000,
        "performance": 65,
    },
]


def search_products(context):
    products = context.get("products", SAMPLE_PRODUCTS)

    return {
        "products": products,
        "message": "Products searched successfully",
    }


def collect_product_details(context):
    products = context.get("products", [])

    return {
        "products": products,
        "total_products": len(products),
        "message": "Product details collected",
    }


def compare_products(context):
    products = context.get("products", [])

    if not products:
        raise ValueError("No products available for comparison")

    # Rank products from highest to lowest performance
    sorted_products = sorted(
        products,
        key=lambda p: p["performance"],
        reverse=True,
    )

    return {
        "comparison": sorted_products,
        "best_performer": sorted_products[0]["name"],
        "message": "Products compared successfully",
    }


def generate_report(context):
    comparison = context.get("comparison", [])

    report = {
        "title": "WebIntentOS Workflow Report",
        "generated_at": datetime.now().isoformat(),
        "total_products": len(comparison),
        "results": comparison,
    }

    return {
        "report": report,
        "message": "Report generated successfully",
    }


def check_payment(context):
    payment_status = context.get("payment_status", "pending")

    return {
        "payment_status": payment_status,
        "message": "Payment checked successfully",
    }
    
def export_report(context):
    report = context.get("report")

    if not report:
        raise ValueError("No report available to export")

    # Create a reports folder in the project directory
    reports_dir = Path("reports")
    reports_dir.mkdir(exist_ok=True)

    # Generate a unique filename
    filename = (
        f"workflow_report_"
        f"{datetime.now().strftime('%Y%m%d_%H%M%S_%f')}.json"
    )

    file_path = reports_dir / filename

    # Save the report as JSON
    with open(file_path, "w", encoding="utf-8") as file:
        json.dump(report, file, indent=4)

    return {
        "exported_file": str(file_path),
        "message": "Report exported successfully",
    }



# Map action names to their corresponding handler functions
ACTION_HANDLERS = {
    "search_products": search_products,
    "collect_product_details": collect_product_details,
    "compare_products": compare_products,
    "generate_report": generate_report,
    "check_payment": check_payment,
    "export_report": export_report,
}


def execute_workflow(actions, context=None, permissions=None):
    context = context or {}
    permissions = permissions or {}

    approved = permissions.get("approved_steps", [])
    approval_required = permissions.get("approval_required", [])
    blocked = permissions.get("blocked_steps", [])

    execution_log = []

    # Permission and safety checks before running any steps
    if blocked:
        return {
            "success": False,
            "message": "Workflow contains blocked actions",
            "execution_log": [],
            "context": context,
        }

    if any(action not in approved for action in actions):
        return {
            "success": False,
            "message": "All actions must be approved before execution",
            "execution_log": [],
            "context": context,
        }

    if any(action in approval_required for action in actions):
        return {
            "success": False,
            "message": "Human approval required before execution",
            "execution_log": [],
            "context": context,
        }

    # Run each action sequentially and pass updated context forward
    for action_name in actions:
        handler = ACTION_HANDLERS.get(action_name)

        if handler is None:
            return {
                "success": False,
                "message": f"No handler found for {action_name}",
                "execution_log": execution_log,
                "context": context,
            }

        try:
            result = handler(context)
            context.update(result)

            execution_log.append({
                "action": action_name,
                "status": "completed",
                "result": result,
            })

        except Exception as error:
            execution_log.append({
                "action": action_name,
                "status": "failed",
                "error": str(error),
            })

            return {
                "success": False,
                "message": "Workflow execution failed",
                "execution_log": execution_log,
                "context": context,
            }

    return {
        "success": True,
        "message": "Workflow executed successfully",
        "total_steps": len(execution_log),
        "execution_log": execution_log,
        "context": context,
    }