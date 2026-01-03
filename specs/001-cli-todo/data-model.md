# Data Model: CLI Todo Application

**Feature**: CLI Todo Application
**Date**: 2026-01-03
**Branch**: 001-cli-todo

## Task Entity

### Structure
```python
{
    "id": int,           # Unique sequential identifier starting from 1
    "description": str,  # Task description text
    "completed": bool    # Completion status (True = completed, False = incomplete)
}
```

### Constraints and Validation
- **id**: Must be a positive integer, unique within the task list
- **description**: Must be a non-empty string after whitespace removal
- **completed**: Must be a boolean value (True or False)

### Example
```python
{
    "id": 1,
    "description": "Buy groceries",
    "completed": False
}
```

## TaskList Collection

### Structure
- **Type**: List[Task] (Python list containing Task entities)
- **Ordering**: Maintains insertion order with new tasks added to the end
- **ID Management**: Tracks next available ID to ensure uniqueness

### Operations
- **Add**: Append new Task to list with next available ID
- **Get All**: Return complete list of all Tasks
- **Get by ID**: Find Task with matching ID
- **Update**: Modify Task fields by ID
- **Delete**: Remove Task by ID
- **Toggle Complete**: Update completion status by ID

## State Transitions

### Task Completion
- **From**: `completed: False`
- **To**: `completed: True` (via complete operation)
- **Trigger**: User marks task as complete

### Task Reversion
- **From**: `completed: True`
- **To**: `completed: False` (via incomplete operation)
- **Trigger**: User marks completed task as incomplete

## Relationships

### Task to TaskList
- **Type**: One-to-Many (one TaskList contains many Tasks)
- **Cardinality**: Each Task belongs to exactly one TaskList
- **Dependency**: Task existence depends on TaskList membership