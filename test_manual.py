# Manual testing script to verify all functionality
# This script tests the application programmatically

import sys
import io
sys.path.insert(0, 'src')

# Fix Windows console encoding issues
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

from task_manager import TaskManager

def test_all_features():
    """Test all task management features."""
    manager = TaskManager()

    print("=== TESTING TODO APPLICATION ===\n")

    # Test 1: Add task with title only
    print("TEST 1: Add task with title only")
    success, msg, task = manager.create_task("Buy groceries")
    assert success, "Failed to create task"
    assert task.id == 1, "First task should have ID 1"
    print(f"✓ {msg}\n")

    # Test 2: Add task with title and description
    print("TEST 2: Add task with title and description")
    success, msg, task = manager.create_task("Complete project", "Finish the Phase I implementation")
    assert success, "Failed to create task with description"
    assert task.id == 2, "Second task should have ID 2"
    print(f"✓ {msg}\n")

    # Test 3: View all tasks
    print("TEST 3: View all tasks")
    tasks = manager.list_tasks()
    assert len(tasks) == 2, "Should have 2 tasks"
    print(f"✓ Found {len(tasks)} tasks\n")

    # Test 4: Add task with empty title (should fail)
    print("TEST 4: Add task with empty title (should fail)")
    success, msg, task = manager.create_task("")
    assert not success, "Empty title should fail"
    assert "empty" in msg.lower(), "Error message should mention empty"
    print(f"✓ Correctly rejected: {msg}\n")

    # Test 5: Add task with title > 200 chars (should fail)
    print("TEST 5: Add task with title > 200 chars (should fail)")
    long_title = "x" * 201
    success, msg, task = manager.create_task(long_title)
    assert not success, "Long title should fail"
    assert "200" in msg, "Error message should mention 200 character limit"
    print(f"✓ Correctly rejected: {msg}\n")

    # Test 6: Add task with description > 1000 chars (should fail)
    print("TEST 6: Add task with description > 1000 chars (should fail)")
    long_desc = "x" * 1001
    success, msg, task = manager.create_task("Valid title", long_desc)
    assert not success, "Long description should fail"
    assert "1000" in msg, "Error message should mention 1000 character limit"
    print(f"✓ Correctly rejected: {msg}\n")

    # Test 7: Update task title
    print("TEST 7: Update task title")
    success, msg = manager.update_task(1, title="Buy milk and bread")
    assert success, "Failed to update task title"
    tasks = manager.list_tasks()
    assert tasks[0].title == "Buy milk and bread", "Title not updated"
    print(f"✓ {msg}\n")

    # Test 8: Update task description
    print("TEST 8: Update task description")
    success, msg = manager.update_task(1, description="Also buy eggs")
    assert success, "Failed to update task description"
    tasks = manager.list_tasks()
    assert tasks[0].description == "Also buy eggs", "Description not updated"
    print(f"✓ {msg}\n")

    # Test 9: Update non-existent task (should fail)
    print("TEST 9: Update non-existent task (should fail)")
    success, msg = manager.update_task(999, title="Test")
    assert not success, "Update of non-existent task should fail"
    assert "not found" in msg.lower(), "Error message should mention not found"
    print(f"✓ Correctly rejected: {msg}\n")

    # Test 10: Toggle task completion (incomplete → complete)
    print("TEST 10: Toggle task completion (incomplete → complete)")
    success, msg = manager.toggle_task(1)
    assert success, "Failed to toggle task"
    tasks = manager.list_tasks()
    assert tasks[0].completed == True, "Task should be completed"
    assert "complete" in msg, "Message should mention complete status"
    print(f"✓ {msg}\n")

    # Test 11: Toggle task completion (complete → incomplete)
    print("TEST 11: Toggle task completion (complete → incomplete)")
    success, msg = manager.toggle_task(1)
    assert success, "Failed to toggle task"
    tasks = manager.list_tasks()
    assert tasks[0].completed == False, "Task should be incomplete"
    assert "incomplete" in msg, "Message should mention incomplete status"
    print(f"✓ {msg}\n")

    # Test 12: Toggle non-existent task (should fail)
    print("TEST 12: Toggle non-existent task (should fail)")
    success, msg = manager.toggle_task(999)
    assert not success, "Toggle of non-existent task should fail"
    assert "not found" in msg.lower(), "Error message should mention not found"
    print(f"✓ Correctly rejected: {msg}\n")

    # Test 13: Delete task
    print("TEST 13: Delete task")
    success, msg = manager.remove_task(1)
    assert success, "Failed to delete task"
    tasks = manager.list_tasks()
    assert len(tasks) == 1, "Should have 1 task remaining"
    print(f"✓ {msg}\n")

    # Test 14: Delete non-existent task (should fail)
    print("TEST 14: Delete non-existent task (should fail)")
    success, msg = manager.remove_task(999)
    assert not success, "Delete of non-existent task should fail"
    assert "not found" in msg.lower(), "Error message should mention not found"
    print(f"✓ Correctly rejected: {msg}\n")

    # Test 15: View empty task list
    print("TEST 15: Delete remaining task to test empty list")
    success, msg = manager.remove_task(2)
    assert success, "Failed to delete task"
    tasks = manager.list_tasks()
    assert len(tasks) == 0, "Should have no tasks"
    print(f"✓ Empty task list works correctly\n")

    # Test 16: ID auto-increment after deletion
    print("TEST 16: ID auto-increment (should be 3 after deleting 1 and 2)")
    success, msg, task = manager.create_task("New task after deletion")
    assert success, "Failed to create task"
    assert task.id == 3, "ID should be 3 (not reused)"
    print(f"✓ ID correctly incremented to {task.id}\n")

    print("=" * 50)
    print("ALL TESTS PASSED! ✓")
    print("=" * 50)

if __name__ == "__main__":
    try:
        test_all_features()
    except AssertionError as e:
        print(f"\n❌ TEST FAILED: {e}")
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ UNEXPECTED ERROR: {e}")
        sys.exit(1)
