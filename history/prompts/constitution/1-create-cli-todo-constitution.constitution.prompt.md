---
id: 1
title: Create CLI Todo Constitution
stage: constitution
date: 2026-01-03
surface: agent
model: claude-sonnet-4-5-20250929
feature: none
branch: master
user: claude
command: sp.constitution
labels: [constitution,cli,todo,modularity]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
  - .specify/memory/constitution.md
tests:
  - none
---

## Prompt

**Project**: Hackathon-ready CLI Todo Application

**Tech Stack**
- Language: Pure Python (standard library only)
- Runtime: Console/Terminal
- Storage: In-memory only (list or dict, no files, no database)
- No external libraries
- No GUI

**MVP Features**
- Add task
- Delete task
- Update task
- View all tasks
- Mark task as complete/incomplete

**Reusable Intelligence Focus**
- Plan for at least two Agents (e.g., CLI Agent for user interaction, Task Manager Agent for task logic)
- Reusable Skills as methods (Add, Update, Delete, Toggle Complete, Display)
- High modularity for future hackathons (Skills and Agents should be reusable across projects)

**Constraints & Principles**
- Code must be minimal, clean, highly readable
- No extra features beyond MVP
- Simple in-memory storage
- Emphasize reusability of Agents and Skills
- Follow Python best practices: type hints, clear naming, docstrings, separation of concerns
- Prioritize modularity: Agents as classes, Skills as methods

In sp.constitution:
- Create a comprehensive constitution.md with clear project principles, non-negotiable constraints, coding standards, quality gates, and scope
- Include guidelines for reusable intelligence (Agents, Skills, Sub-Agents if needed)
- Ensure the constitution enforces modularity, readability, and future reusability
- Output only the updated constitution.md content and confirm phase completion

Stop after sp.constitution. Do not generate any other files or proceed further.

## Response snapshot

Created a comprehensive constitution for the CLI Todo Application with 6 core principles focusing on modularity, pure Python standard library usage, in-memory data management, MVP focus, clean code, and Agent-Skill architecture. The constitution includes technology constraints, development workflow standards, and governance rules.

## Outcome

- ✅ Impact: Created project constitution with 6 core principles and governance rules
- 🧪 Tests: none
- 📁 Files: Updated .specify/memory/constitution.md with comprehensive project principles
- 🔁 Next prompts: None
- 🧠 Reflection: Constitution properly enforces modularity, reusability, and hackathon constraints

## Evaluation notes (flywheel)

- Failure modes observed: none
- Graders run and results (PASS/FAIL): PASS
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): N/A