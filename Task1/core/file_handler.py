import json
from models.task import Task
from models.priority_task import PriorityTask

class FileHandler:
    def __init__(self, file_name):
        self.file_name = file_name

    def load(self):
        try:
            with open(self.file_name, 'r') as f:
                data = json.load(f)
            tasks = []
            for item in data:
                if item['type'] == 'normal':
                    task = Task(item['id'], item['name'], item['deadline'])
                    if item['completed']:
                        task.mark_completed()
                    tasks.append(task)
                elif item['type'] == 'priority':
                    task = PriorityTask(item['id'], item['name'], item['deadline'], item['priority'])
                    if item['completed']:
                        task.mark_completed()
                    tasks.append(task)
            return tasks
        except FileNotFoundError:
            return []

    def save(self, tasks):
        data = []
        for task in tasks:
            item = {
                'id': task.get_id(),
                'name': task.get_name(),
                'deadline': task.get_deadline(),
                'completed': task.is_completed(),
            }
            if isinstance(task, PriorityTask):
                item['type'] = 'priority'
                item['priority'] = task.get_priority()
            else:
                item['type'] = 'normal'
            data.append(item)
        with open(self.file_name, 'w') as f:
            json.dump(data, f, indent=4)