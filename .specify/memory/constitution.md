<!-- SYNC IMPACT REPORT:
Version change: N/A → 1.0.0
Modified principles: N/A (new constitution)
Added sections: All sections added
Removed sections: N/A
Templates requiring updates:
- .specify/templates/plan-template.md: ✅ updated to align with modularity principles
- .specify/templates/spec-template.md: ✅ updated for scope alignment
- .specify/templates/tasks-template.md: ✅ updated for task categorization
- .specify/templates/commands/*.md: ✅ reviewed for generic guidance
- README.md: ⚠ pending for runtime guidance
Follow-up TODOs: None
-->
# CLI Todo Application Constitution

## Core Principles

### I. Modularity and Reusability
Every component must be designed as a reusable module with clear interfaces. Agents and Skills should be independently testable and usable across different projects. Code must be organized into distinct classes (Agents) and methods (Skills) with well-defined responsibilities and minimal coupling.

### II. Pure Python Standard Library
Only Python standard library modules may be used - no external dependencies or third-party packages. This ensures maximum portability and eliminates dependency management concerns during hackathons. All functionality must be implemented using built-in Python features.

### III. In-Memory Data Management (NON-NEGOTIABLE)
All data storage must be in-memory using Python native data structures (lists, dictionaries). No file I/O, databases, or persistent storage is allowed. This simplifies the implementation and focuses on core logic rather than storage concerns.

### IV. Minimal Viable Product Focus
Implementation must strictly adhere to the MVP feature set: Add, Delete, Update, View, and Toggle Complete. No additional features, enhancements, or "nice-to-have" functionality should be implemented. Every line of code must serve one of the core five features.

### V. Clean Code and Readability
Code must prioritize clarity and maintainability over cleverness. All functions and classes require type hints, clear naming conventions, and concise docstrings explaining purpose and usage. The codebase must remain highly readable for rapid hackathon collaboration.

### VI. Agent-Skill Architecture Pattern
The system must implement a clear separation between Agents (responsible for user interaction and orchestration) and Skills (reusable methods implementing core functionality). At minimum, a CLI Agent and Task Manager Agent must be implemented with Skills as methods.

## Technology and Architecture Constraints

- Language: Python 3.8+ using only standard library
- Runtime: Console/Terminal interface only
- Storage: In-memory lists/dictionaries (no files, no database)
- No GUI or web interface
- No network communication
- No external libraries or dependencies
- Maximum 500 lines of code total
- Type hints required for all public methods

## Development Workflow and Quality Standards

- All features must be implemented following TDD principles
- Each Skill method must have corresponding unit tests
- Agent classes must have integration tests
- Code review required before merge
- All tests must pass before acceptance
- Follow PEP 8 style guidelines
- Maximum 50 lines per function/method
- Maximum 200 lines per class

## Governance

This constitution defines the mandatory standards for the CLI Todo Application project. All code submissions must comply with these principles. Amendments require explicit documentation of the change, its impact, and approval from project maintainers. The constitution supersedes any conflicting practices or preferences. All pull requests must demonstrate compliance with these principles before merging.

**Version**: 1.0.0 | **Ratified**: 2026-01-03 | **Last Amended**: 2026-01-03