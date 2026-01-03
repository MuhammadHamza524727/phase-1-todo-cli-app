# Implementation Plan: CLI Todo Application

**Branch**: `001-cli-todo` | **Date**: 2026-01-03 | **Spec**: [specs/001-cli-todo/spec.md](specs/001-cli-todo/spec.md)
**Input**: Feature specification from `/specs/001-cli-todo/spec.md`

**Note**: This template is filled in by the `/sp.plan` command. See `.specify/templates/commands/plan.md` for the execution workflow.

## Summary

Implementation of a hackathon-ready CLI Todo Application using pure Python standard library with an Agent-Skill architecture. The system will feature a CLI Agent for user interaction and a Task Manager Agent for task operations, supporting the core MVP features: Add, View, Update, Delete, and Toggle Complete/Incomplete tasks. The application will use in-memory storage with a clean, modular design focused on reusability for future hackathons.

## Technical Context

**Language/Version**: Python 3.8+ (pure standard library)
**Primary Dependencies**: Python standard library only (no external dependencies)
**Storage**: In-memory lists/dictionaries (no files, no database)
**Testing**: Python unittest module (standard library)
**Target Platform**: Console/Terminal interface (cross-platform compatible)
**Project Type**: Single CLI application
**Performance Goals**: <1 second response time for all basic operations
**Constraints**: <500 lines of total code, <200 lines per class, <50 lines per method
**Scale/Scope**: Single-user, local application with in-memory storage

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

1. **Modularity and Reusability**: ✓ Confirmed - System will implement clear Agent-Skill architecture with CLI Agent and Task Manager Agent
2. **Pure Python Standard Library**: ✓ Confirmed - Plan uses only Python standard library modules
3. **In-Memory Data Management**: ✓ Confirmed - Plan specifies in-memory storage using Python native data structures
4. **Minimal Viable Product Focus**: ✓ Confirmed - Plan covers only the 5 core MVP features (Add, View, Update, Delete, Toggle Complete)
5. **Clean Code and Readability**: ✓ Confirmed - Plan will include type hints, clear naming, and docstrings
6. **Agent-Skill Architecture Pattern**: ✓ Confirmed - Plan implements CLI Agent for user interaction and Task Manager Agent for task operations

## Project Structure

### Documentation (this feature)

```text
specs/001-cli-todo/
├── plan.md              # This file (/sp.plan command output)
├── research.md          # Phase 0 output (/sp.plan command)
├── data-model.md        # Phase 1 output (/sp.plan command)
├── quickstart.md        # Phase 1 output (/sp.plan command)
├── contracts/           # Phase 1 output (/sp.plan command)
└── tasks.md             # Phase 2 output (/sp.tasks command - NOT created by /sp.plan)
```

### Source Code (repository root)

```text
src/
├── agents/
│   ├── __init__.py
│   ├── cli_agent.py          # Handles user interaction, command parsing, and output formatting
│   └── task_manager_agent.py # Manages Task entities and provides reusable Skills for task operations
├── models/
│   ├── __init__.py
│   └── task.py               # Defines Task entity with ID, description, and completion status
├── skills/
│   ├── __init__.py
│   └── task_skills.py        # Reusable methods: Add, Update, Delete, Toggle Complete, Display
└── main.py                   # Entry point with main CLI loop

tests/
├── unit/
│   ├── test_task.py          # Unit tests for Task model
│   └── test_task_skills.py   # Unit tests for task skills
├── integration/
│   └── test_agents.py        # Integration tests for agent interactions
└── __init__.py
```

**Structure Decision**: Single project structure selected with clear separation of concerns: models for data, agents for business logic, skills for reusable functionality, and tests for validation.

## Complexity Tracking

> **Fill ONLY if Constitution Check has violations that must be justified**

| Violation | Why Needed | Simpler Alternative Rejected Because |
|-----------|------------|-------------------------------------|
| N/A | N/A | N/A |

## Phase 0: Research Summary

### Agents Architecture
- **CLI Agent**: Handles user input/output, command parsing, and UI formatting
- **Task Manager Agent**: Manages task data and orchestrates task operations
- **Interaction Pattern**: CLI Agent delegates all task operations to Task Manager Agent

### Task Data Model
- **Task Entity**: Dictionary with id (int), description (str), completed (bool)
- **Task Storage**: In-memory list of Task entities with auto-incrementing IDs
- **ID Management**: Sequential IDs starting from 1, preserved after deletions

### CLI Command Structure
- **add <description>**: Add new task with description
- **view**: Display all tasks with ID, description, and completion status
- **complete <id>**: Mark task as complete
- **incomplete <id>**: Mark task as incomplete
- **update <id> <new_description>**: Update task description
- **delete <id>**: Remove task from list

### Skills Mapping
- **Add Skill**: Create new task with next available ID
- **View Skill**: Format and display all tasks
- **Toggle Complete Skill**: Update task completion status
- **Update Skill**: Modify task description
- **Delete Skill**: Remove task by ID

## Phase 1: Design Elements

### Data Model
- Task: {id: int, description: str, completed: bool}
- TaskList: List[Task] with methods for CRUD operations

### API Contracts
- CLI interface with command-line argument parsing
- Agent-to-Agent communication through method calls
- Skills as reusable methods with clear input/output contracts

### Quickstart Guide Elements
- Installation: Python 3.8+ with no dependencies
- Usage: python main.py [command]
- Example commands for each feature
