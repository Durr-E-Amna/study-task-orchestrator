class Context:
    def __init__(self, goal: str, tasks: list):
        self.goal = goal
        self.tasks = tasks
        self.plan = []
        self.schedule = []
        self.notifications = []
        self.validation_result = None
        self.history = []
        
    def log(self, agent_name: str, message: str):
        entry = f"[{agent_name}] {message}"
        self.history.append(entry)
        print(entry)