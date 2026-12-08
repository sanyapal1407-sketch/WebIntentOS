from collections import deque

from app.core.action_registry import get_action


# State transition graphs for each supported workflow
WORKFLOW_GRAPHS = {
    "product_comparison": {
        "start": [("products_found", "search_products")],
        "products_found": [("details_collected", "collect_product_details")],
        "details_collected": [("products_compared", "compare_products")],
        "products_compared": [("completed", "generate_report")],
        "completed": [],
    },
    "payment_investigation": {
        "start": [("payment_checked", "check_payment")],
        "payment_checked": [("completed", "generate_report")],
        "completed": [],
    },
    "monthly_report": {
        "start": [("completed", "generate_report")],
        "generated_report": [("completed", "export_report")],
        "completed": [],
    },
}


def bfs_shortest_path(graph, start, goal):
    # Find the shortest sequence of actions from the start state to the goal state
    queue = deque([(start, [])])
    visited = {start}

    while queue:
        current, path = queue.popleft()

        if current == goal:
            return path

        for next_state, action in graph.get(current, []):
            if next_state not in visited:
                visited.add(next_state)
                queue.append((next_state, path + [action]))

    return None


def plan_workflow(intent_type):
    graph = WORKFLOW_GRAPHS.get(intent_type)

    if graph is None:
        return {
            "success": False,
            "message": "Unsupported intent. Clarification required.",
            "steps": [],
        }

    steps = bfs_shortest_path(graph, "start", "completed")

    if steps is None:
        return {
            "success": False,
            "message": "No valid workflow found.",
            "steps": [],
        }

    # Ensure every planned action exists in the Action Registry
    for action_name in steps:
        if get_action(action_name) is None:
            return {
                "success": False,
                "message": f"Action not registered: {action_name}",
                "steps": [],
            }

    return {
        "success": True,
        "intent": intent_type,
        "algorithm": "BFS",
        "total_steps": len(steps),
        "steps": steps,
        "message": "Workflow planned successfully.",
    }