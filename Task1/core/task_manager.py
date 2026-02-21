class TaskManager:
    def __init__(self):
        self._tasks = []

    def add_task(self, task):
        if self.find_task(task.get_id()):
            return False
        self._tasks.append(task)
        return True

    def find_task(self, tid):
        for task in self._tasks:
            if task.get_id() == tid:
                return task
        return None

    def mark_task_completed(self, tid):
        task = self.find_task(tid)
        if task:
            task.mark_completed()
            return True
        return False

    def delete_task(self, tid):
        task = self.find_task(tid)
        if task:
            self._tasks.remove(task)
            return True
        return False

    def get_all_tasks(self):
        return list(self._tasks)

    def get_tasks_sorted_by_deadline(self):
        from datetime import datetime
        return sorted(
            self._tasks,
            key=lambda t: datetime.strptime(t.get_deadline(), "%Y-%m-%d")
        )