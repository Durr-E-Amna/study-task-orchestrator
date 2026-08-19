from datetime import datetime
from orchestrator import Orchestrator

tasks = [
    {"name": "Database Assignment", "deadline": datetime(2026, 8, 19), "priority": "high"},
    {"name": "HCI Report", "deadline": datetime(2026, 8, 20), "priority": "high"},
    {"name": "AI Chapter 4", "deadline": datetime(2026, 8, 21), "priority": "high"},
    {"name": "ML Lecture", "deadline": None, "priority": "low"}
]

if __name__ == "__main__":
    orchestrator = Orchestrator()
    context = orchestrator.run(
        goal="Create a valid study schedule for this week",
        tasks=tasks
    )

    print("\n=== FINAL REPORT ===")
    print(f"Validation: {context.validation_result}")

    print("\nSchedule:")
    for task in context.schedule:
        deadline_str = task["deadline"].strftime("%b %d") if task["deadline"] else "no deadline"
        print(f"- {task['name']} | {task['priority']} | {deadline_str} | {task['status']}")

    print("\nNotifications:")
    for n in context.notifications:
        print(f"- {n['name']}: {n['status']}")