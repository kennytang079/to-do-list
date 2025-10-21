tasks = []

def add_task (task):
    if task:
        tasks.append([task, False])

def delete_task (none):
    if none:
        tasks.clear()