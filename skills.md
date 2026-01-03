# Task Skills Documentation

## Overview
This document describes the reusable skills implemented in the CLI Todo Application. These skills are designed to be modular and reusable across different projects.

## Skills List

### 1. Add Task Skill
- **Function**: `add_task(description: str)`
- **Purpose**: Creates a new task with the given description
- **Input**: Task description string
- **Output**: Task ID (integer)
- **Validation**: Ensures description is not empty or whitespace only
- **Storage**: Adds task to in-memory list with auto-incremented ID

### 2. Update Task Skill
- **Function**: `update_task(task_id: int, new_description: str)`
- **Purpose**: Updates the description of an existing task
- **Input**: Task ID and new description string
- **Output**: Boolean indicating success
- **Validation**: Checks that task ID exists and new description is not empty

### 3. Delete Task Skill
- **Function**: `delete_task(task_id: int)`
- **Purpose**: Removes a task from the task list
- **Input**: Task ID
- **Output**: Boolean indicating success
- **Validation**: Checks that task ID exists

### 4. Toggle Complete Skill
- **Function**: `toggle_complete(task_id: int)`
- **Purpose**: Toggles the completion status of a task
- **Input**: Task ID
- **Output**: Boolean indicating success
- **Validation**: Checks that task ID exists

### 5. Display Tasks Skill
- **Function**: `display_tasks() -> str`
- **Purpose**: Formats and returns all tasks as a string for display
- **Input**: None
- **Output**: Formatted string representation of all tasks
- **Features**: Shows ID, description, and completion status in a table format

## Architecture Notes
- All skills are implemented as methods within the TaskManagerAgent class
- Skills follow a consistent pattern with proper error handling
- Each skill has input validation and appropriate error messages
- Skills maintain separation of concerns between data management and user interaction