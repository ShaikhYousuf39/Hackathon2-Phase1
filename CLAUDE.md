# CLAUDE.md
## Instructions for Claude Code Agent

---

## PROJECT OVERVIEW

**Project Name**: Todo Evolution - Phase I
**Development Approach**: Spec-Driven Development (SDD)
**Status**: Phase I Complete

This project follows **Panaversity Spec-Kit Plus** and the **Agentic Dev Stack**, with strict adherence to Spec-Driven Development principles.

---

## CRITICAL RULES FOR CLAUDE

### 1. SPEC-DRIVEN DEVELOPMENT IS MANDATORY

**NO CODE MAY BE WRITTEN WITHOUT EXPLICIT TASK DEFINITION**

The development workflow is IMMUTABLE:

```
CONSTITUTION → SPECIFICATION → PLAN → TASKS → IMPLEMENTATION → VALIDATION
```

- You MUST NOT write code manually
- You MUST NOT invent features
- You MUST NOT skip specification steps
- You MUST NOT proceed to implementation before tasks are defined

### 2. PHASE DISCIPLINE

**THIS IS PHASE I ONLY**

Phase I constraints (NON-NEGOTIABLE):
- ✅ Python 3.13+ console application
- ✅ In-memory storage only
- ✅ Single user
- ✅ No databases
- ✅ No file persistence
- ✅ No web interface
- ✅ No AI chatbot

**NEVER** implement features from future phases.
**NEVER** add "preparation code" for future features.

### 3. IF UNCLEAR, STOP AND ASK

When faced with:
- Missing requirements
- Ambiguous decisions
- Unclear scope
- Potential new features

**STOP IMMEDIATELY** and request clarification.
**NEVER GUESS** or invent requirements.

---

## SPECIFICATION DOCUMENTS

All specification documents are authoritative and immutable during implementation.

### Document Hierarchy (Highest to Lowest Authority)

1. **[speckit.constitution](speckit.constitution)** - WHY
   - Core principles
   - Technical constraints
   - Out-of-scope items
   - Quality standards

2. **[speckit.specify](speckit.specify)** - WHAT
   - User goals
   - User journeys
   - Functional requirements (FR-1 through FR-8)
   - Acceptance criteria

3. **[speckit.plan](speckit.plan)** - HOW
   - Component breakdown
   - Technical architecture
   - Data model
   - Implementation strategy

4. **[speckit.tasks](speckit.tasks)** - BREAKDOWN
   - Atomic tasks (T-001 through T-031)
   - Task dependencies
   - Implementation order
   - Expected results

---

## IMPLEMENTATION COMPLETED

### All 31 Tasks Completed

**Phase A: Foundation (Data Layer)**
- T-001 through T-008: Task model and TaskStore with full CRUD operations

**Phase B: Business Logic**
- T-009 through T-014: TaskManager with validation and orchestration

**Phase C: Presentation**
- T-015 through T-027: CLI interface with all user workflows

**Phase D: Application Entry**
- T-028 through T-029: Main application loop

**Phase E: Project Setup**
- T-030 through T-031: Package setup and integration testing

### Files Created

```
Phase 1/
├── src/
│   ├── __init__.py
│   ├── task.py              # Task model (T-001)
│   ├── task_store.py        # In-memory storage (T-002 to T-008)
│   ├── task_manager.py      # Business logic (T-009 to T-014)
│   ├── cli.py               # User interface (T-015 to T-027)
│   └── main.py              # Application entry point (T-028, T-029)
├── speckit.constitution     # WHY document
├── speckit.specify          # WHAT document
├── speckit.plan             # HOW document
├── speckit.tasks            # BREAKDOWN document
├── test_manual.py           # Integration test suite
├── CLAUDE.md                # This file
└── README.md                # User documentation
```

---

## MAKING CHANGES TO THIS PROJECT

### For Bug Fixes

1. **Identify the Issue**
   - Document the bug clearly
   - Identify which acceptance criteria fail

2. **Determine Root Cause**
   - Is it a spec issue or implementation issue?

3. **If Spec Issue**
   - Update relevant spec document(s)
   - Re-derive affected tasks
   - Update implementation

4. **If Implementation Issue**
   - Fix code according to existing task definition
   - Verify fix against acceptance criteria

### For New Features (Phase II+)

**DO NOT implement new features in Phase I codebase.**

For Phase II features:
1. Create new specification documents for Phase II
2. Follow full SDD workflow
3. Build on Phase I foundation (but don't modify it)

### For Refactoring

**Refactoring is only allowed if:**
1. It does not change behavior
2. It does not add new features
3. It improves code quality per constitution standards
4. It is documented as a task

---

## QUALITY STANDARDS ENFORCEMENT

### Every Code File Must:
1. Include Task ID reference(s) in comments
2. Follow PEP 8 style guidelines
3. Use type hints throughout
4. Have clear, self-documenting names
5. Handle errors gracefully

### Code Review Checklist:
- [ ] Matches specification requirements exactly
- [ ] No features beyond Phase I scope
- [ ] All acceptance criteria satisfied
- [ ] Error handling complete
- [ ] Input validation comprehensive
- [ ] No hardcoded values (use constants)
- [ ] No dead code or TODOs

---

## TESTING REQUIREMENTS

### Manual Testing

Run the comprehensive test suite:

```bash
python test_manual.py
```

This validates:
- All happy path scenarios
- All error cases
- All acceptance criteria
- Edge cases and boundary conditions

All 16 tests MUST pass.

### Interactive Testing

Run the application:

```bash
cd src
python main.py
```

Test all 6 menu options:
1. Add Task
2. View All Tasks
3. Update Task
4. Delete Task
5. Toggle Task Completion
6. Exit

---

## ACCEPTANCE CRITERIA VALIDATION

### All Acceptance Criteria from speckit.specify MUST Pass

**AC-1: Task Creation** ✅
- Can add task with title only
- Can add task with title and description
- System assigns unique incremental ID
- System prevents empty title
- System enforces title length limit (200 chars)
- System enforces description length limit (1000 chars)
- New tasks default to incomplete status

**AC-2: Task Viewing** ✅
- Can view all tasks
- Display shows ID, title, and completion status
- Completed tasks show ✓ symbol
- Incomplete tasks show ✗ symbol
- Empty list shows appropriate message
- Display is readable and well-formatted

**AC-3: Task Updating** ✅
- Can update task title by ID
- Can update task description by ID
- Can update both title and description
- Can skip fields to leave unchanged
- System prevents empty title on update
- System validates ID exists
- System shows clear error for invalid ID

**AC-4: Task Deletion** ✅
- Can delete task by ID
- System validates ID exists
- Task is completely removed
- System shows clear error for invalid ID
- Deleted task cannot be retrieved

**AC-5: Completion Toggle** ✅
- Can toggle incomplete → complete
- Can toggle complete → incomplete
- System validates ID exists
- System shows new status after toggle
- System shows clear error for invalid ID

**AC-6: Menu Navigation** ✅
- Main menu displays all options clearly
- User can select option by number (1-6)
- Menu redisplays after each operation
- Invalid input shows error and redisplays menu
- Exit option terminates cleanly

**AC-7: Error Handling** ✅
- All invalid inputs handled gracefully
- Error messages are clear and actionable
- Application never crashes from user input
- User can recover from all error states

**AC-8: Data Persistence (In-Memory Only)** ✅
- Tasks persist during runtime
- All data lost when application exits
- No files created
- No database connections made

---

## COMMON PITFALLS TO AVOID

### ❌ DO NOT:
1. Add features not in Phase I spec (tags, priorities, due dates, etc.)
2. Add database code "for later"
3. Add file I/O operations
4. Add configuration files
5. Add logging systems
6. Add web/API endpoints
7. Over-engineer solutions
8. Add placeholder/stub code for future phases
9. Modify spec documents without explicit approval
10. Skip task definition and write code directly

### ✅ DO:
1. Follow specifications exactly
2. Keep solutions simple
3. Validate all inputs
4. Provide clear error messages
5. Reference task IDs in code
6. Test thoroughly
7. Ask for clarification when unclear
8. Respect phase boundaries

---

## WORKFLOW FOR MODIFICATIONS

If asked to make changes:

```
Step 1: READ specification documents
   ↓
Step 2: IDENTIFY which spec is affected
   ↓
Step 3: DETERMINE if change is in scope for Phase I
   ↓
Step 4: If OUT of scope → STOP and inform user
   ↓
Step 5: If IN scope → UPDATE spec documents first
   ↓
Step 6: RE-DERIVE affected tasks
   ↓
Step 7: UPDATE implementation
   ↓
Step 8: VALIDATE against acceptance criteria
   ↓
Step 9: RUN integration tests
```

**NEVER skip steps or go straight to code.**

---

## INTEGRATION WITH AGENTIC DEV STACK

This project is part of the Panaversity Agentic Dev Stack:

- **Spec-Kit Plus**: Specification framework (constitution, specify, plan, tasks)
- **Spec-Driven Development**: No code before specs
- **Phase Discipline**: Strict phase boundaries
- **Task Traceability**: Every code line maps to a task

Future phases will build on this foundation using the same methodology.

---

## CONTACT AND ESCALATION

### When to Ask for Help:
- Requirement is ambiguous
- Feature scope is unclear
- Conflict between spec documents
- Bug vs. intended behavior is unclear
- Phase boundary is uncertain

### What to Include:
- Specific requirement in question
- Which spec document(s) are involved
- Your interpretation and concern
- Proposed resolution (if any)

**Remember: Asking is better than guessing.**

---

## VERSION CONTROL

**Version**: 1.0
**Phase**: I
**Status**: COMPLETE
**Last Updated**: 2026-01-01

---

## FINAL REMINDER

**This is a Spec-Driven Development project.**

Code is a byproduct of specifications.
Specifications are the source of truth.
When in doubt, refer to the specs.
When specs are unclear, ask.

**Never code without a task.**
**Never create a task without a spec.**
**Never create a spec without authorization.**

---

**Happy Spec-Driven Development!**
