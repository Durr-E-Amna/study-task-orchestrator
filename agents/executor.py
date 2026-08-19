from context import Context

class Executor:
    
    def execute(self, context: Context):
        context.log("Executor", "Scheduling tasks")

        context.schedule = []
        for task in context.plan:
            scheduled_task = {**task, "status": "scheduled"}
            context.schedule.append(scheduled_task)
            context.log("Executor", f"Scheduled: {task['name']}")

        return context