
from app.core.workflow_planner import plan_workflow

test_intents = [
    "product_comparison",
    "payment_investigation",
    "monthly_report"
]

for intent in test_intents:

    print("\nTesting:", intent)

    result = plan_workflow(intent)

    print("Success:", result["success"])
    print("Algorithm:", result.get("algorithm"))
    print("Total Steps:", result.get("total_steps"))
    print("Workflow:", result["steps"])
    print("Message:", result["message"])
