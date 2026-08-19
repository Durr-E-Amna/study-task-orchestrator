from datetime import timedelta
from context import Context


class Validator:

    def execute(self, context: Context):
        context.log("Validator", "Checking schedule for overload")

        high_priority = [t for t in context.schedule if t["priority"] == "high"]

        violation = self._has_overload(high_priority)

        if violation:
            context.validation_result = "invalid"
            context.log("Validator", "Invalid: too many high-priority tasks clustered together")
        else:
            context.validation_result = "valid"
            context.log("Validator", "Valid: schedule passes all checks")

        return context

    def _has_overload(self, high_priority_tasks, window=timedelta(days=2), limit=2):
        deadlines = sorted(t["deadline"] for t in high_priority_tasks if t["deadline"])

        for start in deadlines:
            count = sum(1 for d in deadlines if start <= d <= start + window)
            if count > limit:
                return True
        return False