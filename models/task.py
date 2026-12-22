class Task:
    def __init__(self, task_id, title):
        self.id = task_id
        self.title = title
        self.completed = False
        self.priority = "medium"
        self.deadline = None

    def markCompleted(self):
        self.completed = True
    def reopen(self):
        self.completed = False

    def updateTitle(self, new_title):
        self.title = new_title

    def toDict(self):
        return {
            "id": self.id,
            "title": self.title,
            "completed": self.completed,
            "priority": self.priority,
            "deadline": self.deadline
        }
    @classmethod
    def fromDict(cls, data):
        task = cls(data["id"], data["title"])
        task.completed = data["completed"]
        task.priority = data.get("priority", "medium")
        task.deadline = data.get("deadline", None)
        return task
    
    def setPriority(self, priority):
        self.priority = priority
        
    def setDeadline(self, deadline):
        self.deadline = deadline