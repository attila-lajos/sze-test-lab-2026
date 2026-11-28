Feature: Delete a single To-Do item
  As a user of the API,
  I want to be able to delete a specific to-do item by its ID,
  so that I can remove it from the list.
  
  Scenario: A to-do item exists
    Given the API has a to-do with id 2 and task "Build a Flask API"
    When the user sends a Delete requests with id 2
    Then the response status code should be 204
    And the todo-list should not contain id 2

  Scenario: A to-do item does not exist
    Given the API has a list of to-dos
    When the user sends a Delete requests with id 99
    Then the response status code should be 404
    And the response should contain a "not found" error message
    And the todo-list should be unchanged