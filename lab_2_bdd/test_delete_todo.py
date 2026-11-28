import pytest
from pytest_bdd import scenarios, given, when, then, parsers
import json

# Make the Flask app and its in-memory data store accessible to the tests
from lab_2_bdd.app import app, todos

# Constants
EXISTING_TODO = {"id": 2, "task": "Build a Flask API", "done": True}

# Scenarios
scenarios('./features/delete_todo.feature')

# Fixtures
@pytest.fixture
def client():
    """Provides a test client for the Flask application."""
    with app.test_client() as client:
        yield client

@pytest.fixture
def response(client):
    """A fixture to store the response from an API call."""
    return {}

# Given Steps
@given('the API has a list of to-dos')
@given('the API has a to-do with id 2 and task "Build a Flask API"')
def setup_any_todos():
    """Set up the initial state with a generic list."""
    global TODOS
    global todos
    todos[:] = [
        {"id": 1, "task": "Learn TDD", "done": False},
        {"id": 2, "task": "Build a Flask API", "done": True},
        {"id": 3, "task": "Example TODO", "done": False}
    ]
    TODOS = todos


# When Steps
@when(parsers.parse('the user sends a Delete requests with id {todo_id}'))
def delete_todo(client, response, todo_id):
    """Make a DELETE request to the /todos/<id> endpoint."""
    res = client.delete(f'/todos/{todo_id}')
    response['data'] = res.get_json()
    response['status_code'] = res.status_code

# Then Steps
@then(parsers.parse('the response status code should be {status_code:d}'))
def check_status_code(response, status_code):
    """Check if the response status code is the expected one."""
    assert response["status_code"] == status_code

@then(parsers.parse('the todo-list should not contain id 2'))
def check_response_for_successfull_delete(client):
    """Check if the row has been deleted"""
    res = client.get('todos/2')
    assert res.status_code == 404

@then('the response should contain a "not found" error message')
def check_response_for_not_found(response):
    """Check the status code of a successful delete response"""
    assert 'error' in response['data']
    assert 'not found' in response['data']['error'].lower()

@then('the todo-list should be unchanged')
def check_if_database_has_changed(client):
    res = client.get('/todos').get_json()
    assert res == TODOS
