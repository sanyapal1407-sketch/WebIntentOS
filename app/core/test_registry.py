
from app.core.action_registry import get_all_actions

actions = get_all_actions()

for name, details in actions.items():
    print(name, "->", details)
