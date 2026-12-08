
from app.core.audit_logger import get_audit_logs


logs = get_audit_logs()

print("\nLATEST AUDIT RECORDS")

for log in logs[:8]:
    print("\n-------------------------")
    print("Workflow ID:", log["workflow_id"])
    print("User Role:", log["user_role"])
    print("Action:", log["action"])
    print("Event:", log["event"])
    print("Status:", log["status"])
    print("Timestamp:", log["timestamp"])

print("\nAUDIT VERIFICATION")
print("Total records retrieved:", len(logs))
print("Latest 8 records inspected:", min(8, len(logs)))

if len(logs) >= 8:
    print("Audit records successfully retrieved!")
else:
    print("More audit events are needed.")
