"""Automated test script for Todo Console Application."""

import sys
sys.path.insert(0, 'src')

from services.todo_service import TodoService
from models.task_status import TaskStatus

def test_all_features():
    """Test all 5 core features of the application."""
    print("=" * 60)
    print("          Testing Todo Console Application")
    print("=" * 60)

    # Initialize service
    service = TodoService()

    # Test 1: Add Task
    print("\n[TEST 1] Adding tasks...")
    task1 = service.add_task("Buy groceries", "Milk, bread, eggs")
    print(f"  [OK] Task created: ID={task1.id}, Title='{task1.title}'")
    assert task1.id == 1
    assert task1.title == "Buy groceries"
    assert task1.status == TaskStatus.INCOMPLETE

    task2 = service.add_task("Write report", "Complete Q4 financial report")
    print(f"  [OK] Task created: ID={task2.id}, Title='{task2.title}'")
    assert task2.id == 2

    task3 = service.add_task("Call dentist", "Schedule appointment for next month")
    print(f"  [OK] Task created: ID={task3.id}, Title='{task3.title}'")
    assert task3.id == 3

    # Test 2: View All Tasks
    print("\n[TEST 2] Viewing all tasks...")
    tasks = service.get_all_tasks()
    print(f"  [OK] Retrieved {len(tasks)} tasks")
    assert len(tasks) == 3
    assert tasks[0].id == 1
    assert tasks[1].id == 2
    assert tasks[2].id == 3

    # Test 3: Toggle Status
    print("\n[TEST 3] Toggling task status...")
    success = service.toggle_task_status(1)
    print(f"  [OK] Toggled task 1 status")
    assert success == True
    task = service.get_task_by_id(1)
    assert task.status == TaskStatus.COMPLETE
    print(f"  [OK] Task 1 is now: {task.status.value}")

    success = service.toggle_task_status(1)
    print(f"  [OK] Toggled task 1 status again")
    assert success == True
    task = service.get_task_by_id(1)
    assert task.status == TaskStatus.INCOMPLETE
    print(f"  [OK] Task 1 is now: {task.status.value}")

    # Test 4: Update Task
    print("\n[TEST 4] Updating task...")
    success = service.update_task(2, title="Write quarterly report")
    print(f"  [OK] Updated task 2 title")
    assert success == True
    task = service.get_task_by_id(2)
    assert task.title == "Write quarterly report"
    print(f"  [OK] New title: '{task.title}'")

    success = service.update_task(2, description="Complete Q4 financial report with charts")
    print(f"  [OK] Updated task 2 description")
    assert success == True
    task = service.get_task_by_id(2)
    assert task.description == "Complete Q4 financial report with charts"
    print(f"  [OK] New description: '{task.description}'")

    success = service.update_task(3, title="Schedule dentist", description="Book cleaning appointment")
    print(f"  [OK] Updated task 3 title and description")
    assert success == True

    # Test 5: Delete Task
    print("\n[TEST 5] Deleting task...")
    success = service.delete_task(2)
    print(f"  [OK] Deleted task 2")
    assert success == True

    tasks = service.get_all_tasks()
    print(f"  [OK] {len(tasks)} tasks remaining")
    assert len(tasks) == 2

    task = service.get_task_by_id(2)
    assert task is None
    print(f"  [OK] Task 2 no longer exists")

    # Test edge cases
    print("\n[TEST 6] Testing edge cases...")

    # Get non-existent task
    task = service.get_task_by_id(999)
    assert task is None
    print(f"  [OK] Get non-existent task returns None")

    # Toggle non-existent task
    success = service.toggle_task_status(999)
    assert success == False
    print(f"  [OK] Toggle non-existent task returns False")

    # Update non-existent task
    success = service.update_task(999, title="Test")
    assert success == False
    print(f"  [OK] Update non-existent task returns False")

    # Delete non-existent task
    success = service.delete_task(999)
    assert success == False
    print(f"  [OK] Delete non-existent task returns False")

    # Final state
    print("\n[FINAL STATE]")
    tasks = service.get_all_tasks()
    print(f"  Total tasks: {len(tasks)}")
    for task in tasks:
        status_display = task.status.value.capitalize()
        print(f"    ID={task.id}, Title='{task.title}', Status={status_display}")

    print("\n" + "=" * 60)
    print("          ALL TESTS PASSED!")
    print("=" * 60)
    print("\n[OK] All 5 core features working correctly:")
    print("  1. Add Task")
    print("  2. View Tasks")
    print("  3. Toggle Status")
    print("  4. Update Task")
    print("  5. Delete Task")
    print()

if __name__ == "__main__":
    try:
        test_all_features()
    except AssertionError as e:
        print(f"\n[X] TEST FAILED: {e}")
        sys.exit(1)
    except Exception as e:
        print(f"\n[X] ERROR: {e}")
        sys.exit(1)
