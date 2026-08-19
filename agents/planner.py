from context import Context


class Planner:
   
    def execute(self, context: Context):
        context.log("Planner", "Sorting tasks by deadline")

        def sort_key(task):
            return (task["deadline"] is None, task["deadline"])

        context.plan = sorted(context.tasks, key=sort_key)

        for t in context.plan:
            deadline_str = t["deadline"].strftime("%b %d") if t["deadline"] else "no deadline"
            context.log("Planner", f"Queued: {t['name']} ({deadline_str})")

        return context