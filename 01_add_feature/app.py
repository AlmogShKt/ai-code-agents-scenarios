"""
Task Manager API - Demonstrates adding a new feature with AI assistance

This Flask app shows how Copilot can help add a new endpoint to an existing API.
The new feature: marking tasks as completed with proper validation and error handling.
"""

from flask import Flask, request, jsonify
from datetime import datetime
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = Flask(__name__)

# In-memory storage for demo purposes
# In a real app, this would be a database
tasks = {}
next_task_id = 1


@app.route("/tasks", methods=["GET"])
def get_tasks():
    """Retrieve all tasks"""
    return jsonify({"tasks": list(tasks.values()), "count": len(tasks)})


@app.route("/tasks", methods=["POST"])
def create_task():
    """Create a new task"""
    global next_task_id

    # Validate request data
    data = request.get_json()
    if not data or "title" not in data:
        return jsonify({"error": "Title is required"}), 400

    # Create new task
    task = {
        "id": next_task_id,
        "title": data["title"],
        "description": data.get("description", ""),
        "completed": False,
        "created_at": datetime.utcnow().isoformat(),
        "completed_at": None,
    }

    tasks[next_task_id] = task
    next_task_id += 1

    logger.info(f"Created task {task['id']}: {task['title']}")
    return jsonify(task), 201


@app.route("/complete-task/<int:task_id>", methods=["POST"])
def complete_task(task_id):
    """
    NEW FEATURE: Mark a task as completed

    This endpoint was added with Copilot assistance. It demonstrates:
    - Input validation (task existence)
    - State validation (not already completed)
    - Proper timestamp handling
    - Appropriate HTTP responses
    """

    # Validate task exists
    if task_id not in tasks:
        logger.warning(f"Attempt to complete non-existent task {task_id}")
        return jsonify({"error": "Task not found", "task_id": task_id}), 404

    task = tasks[task_id]

    # Check if task is already completed
    if task["completed"]:
        logger.info(f"Task {task_id} already completed")
        return jsonify({"message": "Task already completed", "task": task}), 200

    # Mark task as completed
    # Copilot suggested using UTC timestamp for consistency
    completion_time = datetime.utcnow().isoformat()
    task["completed"] = True
    task["completed_at"] = completion_time

    logger.info(f"Completed task {task_id}: {task['title']}")

    return jsonify({"message": "Task completed successfully", "task": task}), 200


@app.route("/tasks/<int:task_id>", methods=["GET"])
def get_task(task_id):
    """Get a specific task by ID"""
    if task_id not in tasks:
        return jsonify({"error": "Task not found"}), 404

    return jsonify(tasks[task_id])


@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors with JSON response"""
    return jsonify({"error": "Endpoint not found"}), 404


@app.errorhandler(500)
def internal_error(error):
    """Handle 500 errors with JSON response"""
    logger.error(f"Internal server error: {error}")
    return jsonify({"error": "Internal server error"}), 500


if __name__ == "__main__":
    # Add some sample data for testing
    sample_tasks = [
        {"title": "Learn Python", "description": "Complete Python tutorial"},
        {"title": "Write tests", "description": "Add unit tests for the API"},
        {"title": "Deploy app", "description": "Deploy to production server"},
    ]

    for task_data in sample_tasks:
        # Use the create_task logic to maintain consistency
        task = {
            "id": next_task_id,
            "title": task_data["title"],
            "description": task_data["description"],
            "completed": False,
            "created_at": datetime.utcnow().isoformat(),
            "completed_at": None,
        }
        tasks[next_task_id] = task
        next_task_id += 1

    print("Starting Task Manager API...")
    print("Sample tasks created. Try:")
    print("  GET http://localhost:5000/tasks")
    print("  POST http://localhost:5000/complete-task/1")

    app.run(debug=True, host="0.0.0.0", port=5000)
