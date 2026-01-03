# Task API Contract: CLI Todo Application

**Feature**: CLI Todo Application
**Date**: 2026-01-03
**Branch**: 001-cli-todo

## CLI Command Interface

### Add Task Command
- **Command**: `add <description>`
- **Input**: Task description string
- **Output**: Success message with assigned task ID
- **Success Response**: `Task added with ID: {id}`
- **Error Responses**:
  - `Error: Task description cannot be empty`
  - `Error: Invalid command format`

### View Tasks Command
- **Command**: `view`
- **Input**: None
- **Output**: Formatted list of all tasks
- **Success Response**:
```
ID  Description              Status
1   Buy groceries           Incomplete
2   Complete project        Complete
```
- **Error Responses**: `No tasks found`

### Complete Task Command
- **Command**: `complete <task_id>`
- **Input**: Task ID (integer)
- **Output**: Success confirmation
- **Success Response**: `Task {id} marked as complete`
- **Error Responses**:
  - `Error: Task with ID {id} not found`
  - `Error: Invalid task ID format`

### Incomplete Task Command
- **Command**: `incomplete <task_id>`
- **Input**: Task ID (integer)
- **Output**: Success confirmation
- **Success Response**: `Task {id} marked as incomplete`
- **Error Responses**:
  - `Error: Task with ID {id} not found`
  - `Error: Invalid task ID format`

### Update Task Command
- **Command**: `update <task_id> <new_description>`
- **Input**: Task ID (integer) and new description string
- **Output**: Success confirmation
- **Success Response**: `Task {id} updated successfully`
- **Error Responses**:
  - `Error: Task with ID {id} not found`
  - `Error: Task description cannot be empty`
  - `Error: Invalid task ID format`

### Delete Task Command
- **Command**: `delete <task_id>`
- **Input**: Task ID (integer)
- **Output**: Success confirmation
- **Success Response**: `Task {id} deleted successfully`
- **Error Responses**:
  - `Error: Task with ID {id} not found`
  - `Error: Invalid task ID format`

## Agent Interface Contracts

### Task Manager Agent Methods

#### add_task(description: str) -> int
- **Purpose**: Create a new task with the given description
- **Precondition**: Description is a non-empty string
- **Postcondition**: Task is added to the task list with unique ID
- **Return**: The ID of the newly created task
- **Exceptions**: ValueError if description is empty

#### get_all_tasks() -> List[dict]
- **Purpose**: Retrieve all tasks in the task list
- **Precondition**: None
- **Postcondition**: None
- **Return**: List of all task dictionaries
- **Exceptions**: None

#### get_task_by_id(task_id: int) -> dict
- **Purpose**: Retrieve a specific task by its ID
- **Precondition**: Task ID exists in the task list
- **Postcondition**: None
- **Return**: Task dictionary with matching ID
- **Exceptions**: ValueError if task ID not found

#### update_task(task_id: int, description: str) -> bool
- **Purpose**: Update the description of an existing task
- **Precondition**: Task ID exists, description is non-empty
- **Postcondition**: Task description is updated
- **Return**: True if successful, False otherwise
- **Exceptions**: ValueError if task ID not found or description is empty

#### toggle_task_completion(task_id: int, completed: bool) -> bool
- **Purpose**: Update the completion status of a task
- **Precondition**: Task ID exists
- **Postcondition**: Task completion status is updated
- **Return**: True if successful, False otherwise
- **Exceptions**: ValueError if task ID not found

#### delete_task(task_id: int) -> bool
- **Purpose**: Remove a task from the task list
- **Precondition**: Task ID exists
- **Postcondition**: Task is removed from the task list
- **Return**: True if successful, False otherwise
- **Exceptions**: ValueError if task ID not found