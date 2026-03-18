import config


class TaskManager:
    def __init__(self, data):
        self.tasks = data

    def get_tasks(self) -> list:
        return self.tasks

    def _generate_id(self):
        task_id = max((elem['id'] for elem in self.tasks), default=0) + 1
        return task_id

    def add_task(self, task_text: str) -> dict:
        task_id = self._generate_id()
        new_task = {
            'id': task_id,
            'task': task_text,
            'status': False
        }
        self.tasks.append(new_task)
        return new_task

    def del_task(self, task_id: int) -> dict:
        for i, elem in enumerate(self.tasks):
            if elem['id'] == task_id:
                return self.tasks.pop(i)

    def switch_status(self, id_value: int) -> bool:
        for elem in self.tasks:
            if elem['id'] == id_value:
                elem['status'] = not elem['status']
                return elem['status']

    def edit_task(self, id_value, upd_task):
        for elem in self.tasks:
            if elem['id'] == id_value:
                elem['task'] = upd_task
                return upd_task


class Validator:
    def __init__(self, manager_obj):
        self.manager = manager_obj

    def is_exists(self, task_id: int) -> bool:
        return any(elem['id'] == task_id for elem in self.manager.tasks)
