from flask import Flask, jsonify, request

app = Flask(__name__)

# In-memory data store
todos = [
    {"id": 1, "task": "Learn TDD", "done": False},
    {"id": 2, "task": "Build a Flask API", "done": True},
]

@app.route('/')
def index():
    return "Welcome"

@app.route('/todos', methods=['GET', 'POST'])
def get_todos():
    if request.method == 'GET':
        return jsonify(todos)
    elif request.method == 'POST':
        new_todo = {
            'id': max(todo['id'] for todo in todos) + 1 if todos else 1,
            'task': request.json['task'],
            'done': False  # New tasks are not done by default
        }
        todos.append(new_todo)
        return jsonify(new_todo), 201

@app.route('/todos/<int:todo_id>', methods=['GET'])
def get_single_todo(todo_id):
    """
    Handles GET requests for a single to-do item by its ID.
    """
    # Find the todo with the matching ID
    todo = next((item for item in todos if item["id"] == todo_id), None)
    
    if todo:
        # If found, return the todo item with a 200 OK status
        return jsonify(todo), 200
    else:
        # If not found, return an error message with a 404 Not Found status
        return jsonify({"error": f"Todo with id {todo_id} not found"}), 404

@app.route('/todos/<int:todo_id>', methods=['DELETE'])
def delete_single_todo(todo_id):
    """
    Handles DELETE requests for a single to-do item by its ID.
    """
    # Find the todo with the matching ID
    todo = next((item for item in todos if item["id"] == todo_id), None)
        
    if todo:
        # If found, delete the todo item and return a 204 No Content status
        todos.remove(todo)
        return '', 204
    else:
        # If not found, return an error message with a 404 Not Found status
        return jsonify({"error": f"Todo with id {todo_id} not found"}), 404
