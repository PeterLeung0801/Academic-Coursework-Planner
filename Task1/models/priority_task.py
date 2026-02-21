from models.task import Task

class PriorityTask(Task):
    def __init__(self, tid, name, deadline, priority="Normal"):
        super().__init__(tid, name, deadline)
        self.__priority = priority

    def get_priority(self):
        return self.__priority

    def display(self):
        status = " [Completed]" if self.is_completed() else ""
        return f"{self.get_name()} (ID: {self.get_id()}) | Deadline: {self.get_deadline()} | Priority: {self.__priority}{status}"