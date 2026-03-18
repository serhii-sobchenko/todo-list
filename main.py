import database
import config
from logic import TaskManager, Validator

data = database.load_data(config.DATA)

manager = TaskManager(data)

validator = Validator(manager)


def return_to_menu(current_id):
    if current_id == 0:
        return True


def update_task(fn, *arg):
    result = fn(*arg)
    database.save_data(config.DATA, data)
    return result


def start_app():
    while True:
        print(manager.get_tasks())
        user_command = input(
            'Type "1" to create a new task\nType "2" to change status\nType "3" to delete task\nType "4" to edit task\nType "5" to exit: ')
        if user_command == '1':
            new_task = input("Type a new task: ")
            created_task = update_task(manager.add_task, new_task)
            print(f"{created_task} is created!")
        elif user_command == '2':
            while True:
                try:
                    user_input = input(
                        "Enter task ID to change status\nor type '0' to return to menu: ")
                    current_id = int(user_input)
                    result = return_to_menu(current_id)
                    if result:
                        break
                    if validator.is_exists(current_id):
                        result = update_task(manager.switch_status, current_id)
                        print(f"Task status updated to {result}!")
                        break
                    else:
                        print("Wrong ID!")
                except ValueError:
                    print("Numbers only!")
        elif user_command == '3':
            while True:
                try:
                    user_input = input(
                        "Enter task ID to delete\nor type '0' to return to menu: ")
                    current_id = int(user_input)
                    result = return_to_menu(current_id)
                    if result:
                        break
                    if validator.is_exists(current_id):
                        result = update_task(manager.del_task, current_id)
                        print(f"Task # {result['id']} is deleted!")
                        break
                    else:
                        print("Wrong ID!")
                except ValueError:
                    print("Numbers only!")
        elif user_command == '4':
            while True:
                try:
                    user_input = input(
                        "Enter task ID to edit\nor type '0' to return to menu: ")
                    user_input_int = int(user_input)
                    result = return_to_menu(user_input_int)
                    if result:
                        break
                    if validator.is_exists(user_input_int):
                        upd_task = input("Type a new task: ")
                        update_task(manager.edit_task,
                                    user_input_int, upd_task)
                        break
                    else:
                        print("Wrong ID!")
                except ValueError:
                    print("Numbers only!")
        elif user_command == '5':
            print('Bye!')
            break


start_app()
