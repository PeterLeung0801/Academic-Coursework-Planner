class Task:
    def __init__(self, tid, name, deadline):
        self.__tid = tid
        self.__name = name
        self.__deadline = deadline
        self.__completed = False

    def get_id(self):
        return self.__tid

    def get_name(self):
        return self.__name

    def get_deadline(self):
        return self.__deadline

    def is_completed(self):
        return self.__completed

    def mark_completed(self):
        self.__completed = True

    def display(self):
        status = " [Completed]" if self.__completed else ""
        return f"{self.__name} (ID: {self.__tid}) | Deadline: {self.__deadline}{status}"