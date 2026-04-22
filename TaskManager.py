# Final Exam AIDI 2004 - LaxmanNeupane

class TaskManager:
    def __init__(self):
        self.tasks = []

    def addTask(self, title, priority):
        task = {
            "id": len(self.tasks) + 1,
            "title": title,
            "priority": priority
        }
        self.tasks.append(task)
        return task

    def deleteTask(self, task_id):
        # Deletes a task by its ID and returns True if removed, otherwise False
        for task in self.tasks:
            if task["id"] == task_id:
                self.tasks.remove(task)
                return True
        return False
