from models.task import Task
import json
from pathlib import Path
from datetime import datetime
TASKS_FILE = Path(__file__).resolve().parent.parent / "data" / "tasks.json"

class TaskManager:
    def __init__(self):
        self.tasks = []
        self.next_id = 1
        self.loadTasks()

    def addTask(self, title):
        if not title.strip():
            raise ValueError("Task title cannot be empty.")

        task = Task(self.next_id, title.strip())

        self.tasks.append(task)
        self.next_id += 1
        
        self.saveTasks()

        return f"Task #{task.id} created successfully!"

    def listTasks(self):
        if not self.tasks:
            return "No tasks found."

        result = "Task List:\n"

        for task in self.tasks:
            status = "[x]" if task.completed else "[ ]"
            result += f"{task.id}. {status} {task.title}\n"

        return result

    def showTask(self, task_id):
        for task in self.tasks:
            if task.id == task_id:
                return (
                    f"ID: {task.id}\n"
                    f"Title: {task.title}\n"
                    f"Completed: {task.completed}"
                    f"Priority: {task.priority}\n"
                    f"Deadline: {task.deadline or 'Not set'}"
                )

        raise ValueError(f"Task #{task_id} not found.")

    def updateTask(self, task_id, new_title):
        if not new_title.strip():
            raise ValueError("Task title cannot be empty.")

        for task in self.tasks:
            if task.id == task_id:
                task.updateTitle(new_title.strip())
                self.saveTasks()
                return f"Task #{task_id} updated successfully!"

        raise ValueError(f"Task #{task_id} not found.")

    def completeTask(self, task_id):
        for task in self.tasks:
            if task.id == task_id:
                task.markCompleted()
                self.saveTasks()
                return f"Task #{task_id} completed!"

        raise ValueError(f"Task #{task_id} not found.")

    def deleteTask(self, task_id):
        for task in self.tasks:
            if task.id == task_id:
                self.tasks.remove(task)
                self.saveTasks()
                return f"Task #{task_id} deleted successfully!"

        raise ValueError(f"Task #{task_id} not found.")
    def saveTasks(self):
        TASKS_FILE.parent.mkdir(parents=True, exist_ok=True)
    
        data = [task.toDict() for task in self.tasks]
    
        with TASKS_FILE.open("w", encoding="utf-8") as file:
            json.dump(data, file, indent=4, ensure_ascii=False)
    def loadTasks(self):
        if not TASKS_FILE.exists():
            return

        with TASKS_FILE.open("r", encoding="utf-8") as file:
            data = json.load(file)

        if not isinstance(data, list):
            raise ValueError("Invalid tasks.json format")

        tasks = []

        for item in data:
            if not isinstance(item, dict):
                raise ValueError("Invalid task record")

            if (
                type(item.get("id")) is not int
                or item["id"] <= 0
                or not isinstance(item.get("title"), str)
                or not item["title"].strip()
                or type(item.get("completed")) is not bool
            ):
                raise ValueError("Invalid task data")

            tasks.append(Task.fromDict(item))

        ids = [task.id for task in tasks]

        if len(ids) != len(set(ids)):
            raise ValueError("Duplicate task IDs found")

        self.tasks = tasks
        self.next_id = max(ids, default=0) + 1
    
    def pendingTasks(self):
        pending = [
                task for task in self.tasks
                if not task.completed
        ]
        if not self.tasks:
            return "No pending tasks found."
        result = "Pending Tasks:\n"
        for task in pending:
                 result += (
            f"{task.id}. [ ] {task.title}\n"
        )
        return result
    

    def completedTasks(self):
            if not self.tasks:
                return "No completed tasks found."
            result = "Completed Tasks:\n"
            for task in self.tasks:
                if task.completed:
                     result += (
                f"{task.id}. [x] {task.title}\n"
            )
            return result    
    def searchTasks(self, keyword):
        keyword = keyword.strip().lower()
        if not keyword.strip():
            raise ValueError("Search keyword cannot be empty.")
        matches = [
            task for task in self.tasks
            if keyword.lower() in task.title.lower()
        ]
        if not matches:
            return "No matching tasks found."
        result = "Search Results:\n"
        for task in matches:
            status = "[x]" if task.completed else "[ ]"
            result += f"{task.id}. {status} {task.title}\n"
        return result
    
    def taskStats(self):
        total = len(self.tasks)
        completed = sum(1 for task in self.tasks
                        if task.completed
                        )
        pending  = total - completed
        completionRate = (completed / total) * 100 if total else 0
        print(f"{completionRate:.1f}%")
        result = (
    "Task Statistics:\n"
    f"Total: {total}\n"
    f"Completed: {completed}\n"
    f"Pending: {pending}\n"
    f"Completion Rate: {completionRate:.1f}%"
)
        return result
    
    def setPriority(self, task_id, priority):
        valid_priorities = ("low", "medium", "high")
        if priority not in valid_priorities:
            raise ValueError(
            "Priority must be low, medium, or high."
        )
        for task in self.tasks:
            if task.id == task_id:
                task.setPriority(priority)
                self.saveTasks()
                
                return  f"Task #{task_id} priority set to {priority.upper()}."
            raise ValueError(f"Task #{task_id} not found.")
    def setDeadline(self, task_id, deadline):
        try:
            parsed_date = datetime.strptime(deadline, "%Y-%m-%d")
        except ValueError:
            raise ValueError(
                "Invalid date. Use YYYY-MM-DD format."
            )
        if parsed_date.strftime("%Y-%m-%d") != deadline:
            raise ValueError(
            "Invalid date. Use YYYY-MM-DD format."
        )

        for task in self.tasks:
            if task.id == task_id:
                task.setDeadline(deadline)
                self.saveTasks()

                return f"Task #{task_id} deadline set to {deadline}."

        raise ValueError(f"Task #{task_id} not found.")
    
    def reopenTask(self, task_id):

        for task in self.tasks:
            if task.id == task_id:
                if not task.completed:
                    return f"Task #{task_id} is already pending."
                task.reopen()
                self.saveTasks()
                return f"Task #{task_id} reopened successfully!"
        raise ValueError(f"Task #{task_id} not found.")
    
    def clearCompleted(self):

        total = len(self.tasks)
        pending = [
            task for task in self.tasks
            if not task.completed
        ]
        removed = total - len(pending)
        if removed == 0:
            return "No completed tasks to remove."
        self.tasks = pending
        self.saveTasks()
        return f"{removed} completed tasks removed."
    
    