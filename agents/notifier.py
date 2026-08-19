from datetime import datetime, timedelta
from context import Context


class Notifier:

    def execute(self, context: Context):
        context.log("Notifier", "Checking task deadlines")

        urgent_window = timedelta(days=2)
        now = datetime(2026, 8, 18)

        context.notifications = []
        for task in context.plan:
            if task["deadline"] is None:
                continue

            time_left = task["deadline"] - now

            if time_left < timedelta(0):
                context.notifications.append({"name": task["name"], "status": "overdue"})
                context.log("Notifier", f"OVERDUE: {task['name']}")
            elif time_left <= urgent_window:
                context.notifications.append({"name": task["name"], "status": "urgent"})
                context.log("Notifier", f"URGENT: {task['name']}")

        return context