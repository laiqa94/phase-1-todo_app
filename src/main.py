"""Main entry point for the Todo Console Application."""

from services.todo_service import TodoService
from cli.menu import display_main_menu, display_error
from cli.handlers import (
    handle_add_task,
    handle_view_tasks,
    handle_toggle_status,
    handle_update_task,
    handle_delete_task,
)
from cli.validators import validate_menu_choice


def main() -> None:
    """Main application loop."""
    # Initialize service
    service = TodoService()

    # Display startup warning
    print("\n" + "=" * 60)
    print("          Welcome to Todo Console Application")
    print("=" * 60)
    print("\n[!] WARNING: All data is stored in memory only.")
    print("    Your tasks will be lost when you exit.\n")
    print("=" * 60)

    # Main loop
    while True:
        display_main_menu()

        try:
            choice_str = input("Enter your choice (1-6): ")
            choice = validate_menu_choice(choice_str, 1, 6)

            if choice == 1:
                handle_add_task(service)
            elif choice == 2:
                handle_view_tasks(service)
            elif choice == 3:
                handle_update_task(service)
            elif choice == 4:
                handle_delete_task(service)
            elif choice == 5:
                handle_toggle_status(service)
            elif choice == 6:
                # Exit confirmation
                confirm = input("\nAre you sure you want to exit? (y/n): ").strip().lower()
                if confirm in ["y", "yes"]:
                    print("\n" + "=" * 60)
                    print("          Exiting Application")
                    print("=" * 60)
                    print("\n[!] REMINDER: All tasks have been deleted from memory.")
                    print("\nThank you for using Todo Console App!")
                    print("Goodbye!\n")
                    break
                else:
                    print("\n[i] Exit cancelled. Returning to main menu...")
            else:
                display_error("Feature not yet implemented")

        except ValueError as e:
            display_error(str(e))
        except KeyboardInterrupt:
            print("\n\n" + "=" * 60)
            print("          Application Interrupted")
            print("=" * 60)
            print("\n[!] REMINDER: All tasks have been deleted from memory.")
            print("\nGoodbye!\n")
            break


if __name__ == "__main__":
    main()
