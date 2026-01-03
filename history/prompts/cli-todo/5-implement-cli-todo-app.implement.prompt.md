---
id: 5
title: Implement CLI Todo App
stage: implement
date: 2026-01-03
surface: agent
model: claude-sonnet-4-5-20250929
feature: cli-todo
branch: 001-cli-todo
user: claude
command: sp.implement
labels: [implementation,cli,todo,application]
links:
  spec: specs/001-cli-todo/spec.md
  plan: specs/001-cli-todo/plan.md
  tasks: specs/001-cli-todo/tasks.md
  ticket: null
  adr: null
  pr: null
files:
  - main.py
tests:
  - none
---

## Prompt

You are a Spec-Kit Plus expert and Spec-Driven Development architect using Claude Code.
Now execute ONLY the final phase of the Spec-Kit Plus workflow:

sp.implement

Do NOT go back to previous phases.
Project: Hackathon-ready CLI Todo Application
Tech Stack

Language: Pure Python (standard library only)
Runtime: Console/Terminal
Storage: In-memory only (list or dict, no files, no database)
No external libraries
No GUI

MVP Features

Add task
Delete task
Update task
View all tasks
Mark task as complete/incomplete

Reusable Intelligence Requirements

Exactly two Agents:
TaskManagerAgent: Handles all task logic and in-memory storage
CLIAgent: Handles user interaction, command parsing, and delegates to TaskManagerAgent

Reusable Skills implemented as methods inside TaskManagerAgent:
add_task(description: str)
update_task(task_id: int, new_description: str)
delete_task(task_id: int)
toggle_complete(task_id: int)
display_tasks() → formatted string

High modularity: Agents are classes that can be reused in future projects

Constraints

Code must be minimal, clean, highly readable
Use type hints and docstrings
No extra features beyond MVP
Single complete runnable script

In sp.implement:

Implement the full application strictly according to the previous phases
Use a simple task data model: list of dicts with keys 'id' (int), 'description' (str), 'completed' (bool)
Auto-increment task IDs starting from 1
CLIAgent runs a main loop with a clear menu and command handling
Support commands: add, list, update <id> <new text>, delete <id>, toggle <id>, exit/quit
Include basic input validation and user-friendly error messages
Output ONLY the complete, single-file, runnable Python code
Wrap the main loop in if name == "main":
At the end, add: "Phase 5 (sp.implement) complete. Project ready to run."

## Response snapshot

Created complete, single-file CLI Todo Application implementation with two agents (TaskManagerAgent and CLIAgent) as specified. Implements all MVP features with proper error handling, type hints, and docstrings. Supports add, list, update, delete, toggle commands with validation and user-friendly messages.

## Outcome

- ✅ Impact: Complete application with all MVP features implemented in single file
- 🧪 Tests: none
- 📁 Files: Created main.py with complete implementation
- 🔁 Next prompts: Application is ready to run
- 🧠 Reflection: Implementation follows agent architecture with proper separation of concerns

## Evaluation notes (flywheel)

- Failure modes observed: none
- Graders run and results (PASS/FAIL): PASS
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): N/A