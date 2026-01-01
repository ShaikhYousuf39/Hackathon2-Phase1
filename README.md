# Todo Evolution - Phase I

A simple, console-based task management application built using **Spec-Driven Development** (SDD) principles.

---

## Overview

Todo Evolution Phase I is an in-memory Python console application for managing tasks. It provides essential CRUD operations (Create, Read, Update, Delete) with a clean, user-friendly command-line interface.

**Key Features:**
- Add tasks with titles and optional descriptions
- View all tasks with completion status
- Update existing tasks
- Delete tasks
- Toggle task completion status
- Simple console menu interface
- In-memory storage (no persistence)

---

## Requirements

- **Python 3.13 or higher**
- No external dependencies (uses Python standard library only)

---

## Installation

1. **Clone or download this repository**

2. **Navigate to the project directory:**
   ```bash
   cd "Hackathon2-Phase1"
   ```

3. **Verify Python version:**
   ```bash
   python --version
   ```
   Should show Python 3.13 or higher.

---

## Running the Application

### Option 1: Run from src directory

```bash
cd src
python main.py
```

### Option 2: Run from project root

```bash
python src/main.py
```

---

## How to Use

### Main Menu

When you start the application, you'll see:

```
================================
   Welcome to Todo Application
================================

=== Todo Application ===
1. Add Task
2. View All Tasks
3. Update Task
4. Delete Task
5. Toggle Task Completion
6. Exit

Enter choice (1-6):
```

### 1. Add Task

- Select option `1`
- Enter a task title (required, max 200 characters)
- Enter a task description (optional, max 1000 characters)
- Task is created with a unique ID and marked as incomplete

**Example:**
```
Enter choice (1-6): 1

--- Add Task ---
Enter task title: Buy groceries
Enter task description (optional): Milk, bread, eggs
✅ Task #1 created: Buy groceries
```

### 2. View All Tasks

- Select option `2`
- See all tasks with ID, completion status, and title
- `✗` indicates incomplete task
- `✓` indicates completed task

**Example:**
```
Enter choice (1-6): 2

=== All Tasks ===
[1] ✗ Buy groceries
[2] ✓ Complete project report
[3] ✗ Call dentist
```

### 3. Update Task

- Select option `3`
- Enter the task ID
- Enter new title (or press Enter to skip)
- Enter new description (or press Enter to skip)

**Example:**
```
Enter choice (1-6): 3

--- Update Task ---
Enter task ID: 1
Enter new title (press Enter to skip): Buy groceries and supplies
Enter new description (press Enter to skip):
✅ Task #1 updated successfully
```

### 4. Delete Task

- Select option `4`
- Enter the task ID to delete
- Task is permanently removed

**Example:**
```
Enter choice (1-6): 4

--- Delete Task ---
Enter task ID to delete: 1
✅ Task #1 deleted successfully
```

### 5. Toggle Task Completion

- Select option `5`
- Enter the task ID
- Task completion status is toggled (incomplete ↔ complete)

**Example:**
```
Enter choice (1-6): 5

--- Toggle Task Completion ---
Enter task ID: 2
✅ Task #2 marked as complete
```

### 6. Exit

- Select option `6`
- Application displays goodbye message and exits
- **All data is lost** (in-memory only)

**Example:**
```
Enter choice (1-6): 6

================================
Thank you for using Todo App!
All data will be lost on exit.
Goodbye!
================================
```

---

## Features and Constraints

### Supported Features

✅ Add tasks with title and optional description
✅ View all tasks in a formatted list
✅ Update task title and/or description
✅ Delete tasks by ID
✅ Toggle task completion status
✅ Input validation and error handling
✅ User-friendly error messages

### Constraints

⚠️ **In-memory storage only** - All data is lost when you exit
⚠️ **Single user** - No authentication or multi-user support
⚠️ **Console only** - No GUI or web interface
⚠️ **Phase I scope** - No advanced features like priorities, due dates, tags, etc.

### Validation Rules

- **Title**: Required, must not be empty, max 200 characters
- **Description**: Optional, max 1000 characters
- **Task ID**: Must be a valid integer that exists in the system
- **Menu choice**: Must be 1-6

---

## Project Structure

```
Phase 1/
├── src/
│   ├── __init__.py          # Package initialization
│   ├── task.py              # Task data model
│   ├── task_store.py        # In-memory storage
│   ├── task_manager.py      # Business logic
│   ├── cli.py               # Console user interface
│   └── main.py              # Application entry point
├── speckit.constitution     # Project principles and constraints
├── speckit.specify          # Feature specifications
├── speckit.plan             # Technical architecture
├── speckit.tasks            # Task breakdown
├── test_manual.py           # Integration test suite
├── CLAUDE.md                # Developer instructions
└── README.md                # This file
```

---

## Testing

### Run Automated Tests

```bash
python test_manual.py
```

This runs a comprehensive test suite covering:
- Adding tasks (valid and invalid)
- Viewing tasks (empty and populated lists)
- Updating tasks (all scenarios)
- Deleting tasks
- Toggling completion
- Error handling
- Edge cases

Expected output:
```
=== TESTING TODO APPLICATION ===
...
==================================================
ALL TESTS PASSED! ✓
==================================================
```

### Manual Testing Checklist

Test all main features:
- [ ] Add a task with title only
- [ ] Add a task with title and description
- [ ] View tasks when list is empty
- [ ] View tasks when list has multiple items
- [ ] Update task title
- [ ] Update task description
- [ ] Update both title and description
- [ ] Try to update with empty title (should fail)
- [ ] Delete a task
- [ ] Toggle task completion (incomplete → complete)
- [ ] Toggle task completion (complete → incomplete)
- [ ] Try invalid menu choice (should show error)
- [ ] Try non-numeric menu input (should show error)
- [ ] Exit application

---

## Example Session

```
================================
   Welcome to Todo Application
================================

=== Todo Application ===
1. Add Task
2. View All Tasks
3. Update Task
4. Delete Task
5. Toggle Task Completion
6. Exit
Enter choice (1-6): 1

--- Add Task ---
Enter task title: Finish Phase I
Enter task description (optional): Complete all tasks and testing
✅ Task #1 created: Finish Phase I

=== Todo Application ===
1. Add Task
2. View All Tasks
3. Update Task
4. Delete Task
5. Toggle Task Completion
6. Exit
Enter choice (1-6): 2

=== All Tasks ===
[1] ✗ Finish Phase I

=== Todo Application ===
1. Add Task
2. View All Tasks
3. Update Task
4. Delete Task
5. Toggle Task Completion
6. Exit
Enter choice (1-6): 5

--- Toggle Task Completion ---
Enter task ID: 1
✅ Task #1 marked as complete

=== Todo Application ===
1. Add Task
2. View All Tasks
3. Update Task
4. Delete Task
5. Toggle Task Completion
6. Exit
Enter choice (1-6): 2

=== All Tasks ===
[1] ✓ Finish Phase I

=== Todo Application ===
1. Add Task
2. View All Tasks
3. Update Task
4. Delete Task
5. Toggle Task Completion
6. Exit
Enter choice (1-6): 6

================================
Thank you for using Todo App!
All data will be lost on exit.
Goodbye!
================================
```

---

## Error Handling

The application handles all common errors gracefully:

### Invalid Title
```
❌ Error: Title cannot be empty
❌ Error: Title too long (max 200 characters)
```

### Invalid Description
```
❌ Error: Description too long (max 1000 characters)
```

### Invalid Task ID
```
❌ Error: Task not found with ID: 999
```

### Invalid Menu Choice
```
Invalid choice. Please enter a number between 1 and 6.
```

### Invalid Numeric Input
```
❌ Error: Invalid input. Please enter a number.
```

---

## Limitations

This is **Phase I** only, with intentional limitations:

- ❌ No data persistence (tasks lost on exit)
- ❌ No file storage or database
- ❌ No priorities or due dates
- ❌ No categories or tags
- ❌ No search or filtering
- ❌ No task sorting
- ❌ No reminders or notifications
- ❌ No undo/redo functionality
- ❌ No multi-user support
- ❌ No web or GUI interface

These features may be added in future phases.

---

## Development Approach

This project was built using **Spec-Driven Development (SDD)**:

1. **Constitution** - Defined principles and constraints
2. **Specification** - Detailed functional requirements
3. **Plan** - Technical architecture and strategy
4. **Tasks** - Atomic, testable implementation tasks (31 tasks)
5. **Implementation** - Code generated from task specifications
6. **Validation** - Comprehensive testing against acceptance criteria

**Key Principle**: No code was written without an explicit task definition.

For more details, see [CLAUDE.md](CLAUDE.md).

---

## Troubleshooting

### Unicode Display Issues (Windows)

If you see encoding errors with checkmarks (✓) or error symbols (❌):

1. Use Windows Terminal instead of Command Prompt
2. Or set console to UTF-8:
   ```bash
   chcp 65001
   python src/main.py
   ```

### Python Version Error

If you get "Python not found" or version is too old:

1. Download Python 3.13+ from [python.org](https://www.python.org/downloads/)
2. Ensure Python is in your system PATH
3. Restart your terminal

### Import Errors

If you get "ModuleNotFoundError":

1. Ensure you're in the correct directory
2. Run from `src/` directory OR
3. Use `python src/main.py` from project root

---

## Future Phases

Phase I provides the foundation. Future phases may include:

- **Phase II**: File-based persistence, task priorities
- **Phase III**: Web interface, multi-user support
- **Phase IV**: AI-powered features, advanced search

Each phase will be built using the same Spec-Driven Development approach.

---

## Contributing

This project follows strict Spec-Driven Development principles:

1. **All features must be specified first**
2. **No code without task definition**
3. **Respect phase boundaries**

Before making changes:
1. Read [CLAUDE.md](CLAUDE.md) for development rules
2. Review specification documents (speckit.*)
3. Follow the SDD workflow

---

## License

This is an educational project developed as part of the Panaversity Agentic Dev Stack.

---

## Support

For issues or questions:
1. Check [CLAUDE.md](CLAUDE.md) for developer guidelines
2. Review specification documents (speckit.*)
3. Run `python test_manual.py` to verify installation

---

## Acknowledgments

- Built using **Panaversity Spec-Kit Plus**
- Follows **Agentic Dev Stack** principles
- Developed with **Spec-Driven Development (SDD)**

---

**Version**: 1.0
**Phase**: I
**Status**: Complete
**Last Updated**: 2026-01-01

---

**Enjoy using Todo Evolution Phase I!**
