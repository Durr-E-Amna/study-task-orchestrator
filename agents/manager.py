from datetime import timedelta
from context import Context
from agents.planner import Planner
from agents.executor import Executor
from agents.notifier import Notifier
from agents.validator import Validator


class Manager:

    def __init__(self):
        self.planner = Planner()
        self.executor = Executor()
        self.notifier = Notifier()
        self.validator = Validator()
        self.max_revisions = 1

    def run(self, context: Context):
        context.log("Manager", "Starting run")

        self.planner.execute(context)
        self._run_parallel(context)
        self.validator.execute(context)

        revisions_used = 0
        while context.validation_result == "invalid" and revisions_used < self.max_revisions:
            context.log("Manager", "Validation failed. Revising schedule...")
            self._revise(context)
            revisions_used += 1

            self.planner.execute(context)
            self._run_parallel(context)
            self.validator.execute(context)

        if context.validation_result == "invalid":
            context.log("Manager", "Maximum revisions reached. Stopping with failure report.")
        else:
            context.log("Manager", "Finished. Schedule is valid.")

        return context

    def _run_parallel(self, context: Context):
        self.executor.execute(context)
        self.notifier.execute(context)

    def _revise(self, context: Context):
        cluster = self._find_overloaded_cluster(context)
        if not cluster:
            return

        task_to_push = max(cluster, key=lambda t: t["deadline"])
        for t in context.tasks:
            if t["name"] == task_to_push["name"]:
                new_deadline = t["deadline"] + timedelta(days=3)
                context.log(
                    "Manager",
                    f"Rescheduled: {t['name']} ({t['deadline'].strftime('%b %d')} -> {new_deadline.strftime('%b %d')})"
                )
                t["deadline"] = new_deadline

    def _find_overloaded_cluster(self, context: Context, window=None):
        window = window or timedelta(days=2)

        high_priority = [t for t in context.tasks if t["priority"] == "high" and t["deadline"]]
        high_priority.sort(key=lambda t: t["deadline"])

        for start in high_priority:
            cluster = [t for t in high_priority if start["deadline"] <= t["deadline"] <= start["deadline"] + window]
            if len(cluster) > 2:
                return cluster
        return []