import json
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
JSON_PATH = DATA_DIR / "tasks.json"


# Save tasks to JSON
def save_tasks(tasks):

    DATA_DIR.mkdir(parents=True, exist_ok=True)

    try:
        with open(JSON_PATH, "w", encoding="utf-8") as file:
            json.dump(tasks, file, indent=4)

        print("Tasks saved successfully.")

    except (OSError, TypeError) as error:
        print(f"Error saving tasks: {error}")


# Load tasks from JSON
def load_tasks():

    if not JSON_PATH.exists():
        return []

    try:
        with open(JSON_PATH, "r", encoding="utf-8") as file:
            tasks = json.load(file)

        if not isinstance(tasks, list):
            print("Invalid JSON format.")
            return []

        return tasks

    except json.JSONDecodeError:
        print("JSON file is corrupted.")
        return []

    except OSError as error:
        print(f"Error loading tasks: {error}")
        return []


# Test JSON functionality independently
if __name__ == "__main__":

    sample_tasks = [
        {
            "id": 1,
            "description": "Evaluate an AI agent",
            "priority": "High",
            "status": "Pending"
        },
        {
            "id": 2,
            "description": "Test model accuracy",
            "priority": "Medium",
            "status": "Completed"
        }
    ]

    save_tasks(sample_tasks)

    loaded_tasks = load_tasks()

    print("\nLoaded tasks:")
    print(loaded_tasks)