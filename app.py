tasks = []

def add_task(title):
    task = {
        "id": len(tasks) + 1,
        "title": title,
        "completed": False
    }

    tasks.append(task)
    print(f"Task added: {title}")


def view_tasks():
    for task in tasks:
        print(task)

def delete_task(task_id):
    print(f"Deleting task: {task_id}")

if __name__ == "__main__":
    add_task("Learn Git")
    add_task("Practice Git commands")
    view_tasks()