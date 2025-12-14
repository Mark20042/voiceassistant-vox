import json
import os
from datetime import datetime

TASKS_FILE = "tasks.json"

def load_tasks():
    if not os.path.exists(TASKS_FILE):
        return []
    try:
        with open(TASKS_FILE, "r") as f:
            return json.load(f)
    except:
        return []

def save_tasks(tasks):
    with open(TASKS_FILE, "w") as f:
        json.dump(tasks, f, indent=4)

def add_task(description):
    tasks = load_tasks()
    new_task = {
        "id": len(tasks) + 1,
        "task": description,
        "status": "pending",
        "created_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }
    tasks.append(new_task)
    save_tasks(tasks)
    return f"Task added: {description}"

def list_tasks():
    tasks = load_tasks()
    pending_tasks = [t for t in tasks if t["status"] == "pending"]
    if not pending_tasks:
        return "You have no pending tasks."
    
    response = "Here are your tasks: "
    for t in pending_tasks:
        response += f"{t['task']}, "
    return response

def complete_task(keyword):
    tasks = load_tasks()
    found = False
    for t in tasks:
        if keyword.lower() in t["task"].lower() and t["status"] == "pending":
            t["status"] = "completed"
            found = True
            save_tasks(tasks)
            return f"Marked task as completed: {t['task']}"
            
    return f"I couldn't find a pending task associated with {keyword}"
