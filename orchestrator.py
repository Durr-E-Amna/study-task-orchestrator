from context import Context
from agents.manager import Manager


class Orchestrator:

    def __init__(self):
        self.manager = Manager()

    def run(self, goal: str, tasks: list):
        context = Context(goal, tasks)
        context.log("Orchestrator", f"Goal: {goal}")
        self.manager.run(context)
        return context