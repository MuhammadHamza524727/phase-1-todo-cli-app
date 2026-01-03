# Quickstart Guide: CLI Todo Application

**Feature**: CLI Todo Application
**Date**: 2026-01-03
**Branch**: 001-cli-todo

## Prerequisites

- Python 3.8 or higher
- No external dependencies required
- Console/terminal access

## Installation

1. Clone or download the repository
2. Navigate to the project directory
3. Ensure Python 3.8+ is available in your environment

## Usage

### Running the Application

```bash
python main.py [command]
```

### Available Commands

#### Add a Task
```bash
python main.py add "Task description here"
```
**Example**: `python main.py add "Buy groceries"`

#### View All Tasks
```bash
python main.py view
```
**Output**: Lists all tasks with ID, description, and completion status

#### Mark Task as Complete
```bash
python main.py complete [task_id]
```
**Example**: `python main.py complete 1`

#### Mark Task as Incomplete
```bash
python main.py incomplete [task_id]
```
**Example**: `python main.py incomplete 1`

#### Update Task Description
```bash
python main.py update [task_id] "New description"
```
**Example**: `python main.py update 1 "Buy weekly groceries"`

#### Delete a Task
```bash
python main.py delete [task_id]
```
**Example**: `python main.py delete 1`

## Example Workflow

```bash
# Add tasks
python main.py add "Complete project proposal"
python main.py add "Schedule team meeting"
python main.py add "Review documentation"

# View all tasks
python main.py view

# Mark a task as complete
python main.py complete 1

# Update a task
python main.py update 2 "Schedule client meeting"

# Delete a task
python main.py delete 3

# View updated list
python main.py view
```

## Error Handling

- Invalid task IDs will result in clear error messages
- Empty task descriptions are not allowed
- Commands with insufficient arguments will show usage help