"""Input validation utilities for CLI user input."""


def validate_non_empty(value: str, field_name: str) -> str:
    """
    Validate that a string is not empty or whitespace-only.

    Args:
        value: The string value to validate
        field_name: Name of the field for error messages

    Returns:
        Stripped string value

    Raises:
        ValueError: If the value is empty or whitespace-only
    """
    stripped = value.strip()
    if not stripped:
        raise ValueError(f"{field_name} cannot be empty")
    return stripped


def validate_integer(value: str, field_name: str) -> int:
    """
    Validate that a string can be converted to an integer.

    Args:
        value: The string value to validate
        field_name: Name of the field for error messages

    Returns:
        Integer value

    Raises:
        ValueError: If the value cannot be converted to an integer
    """
    try:
        return int(value)
    except ValueError:
        raise ValueError(f"{field_name} must be a valid integer")


def validate_menu_choice(choice: str, min_val: int, max_val: int) -> int:
    """
    Validate that a menu choice is a valid integer within range.

    Args:
        choice: The string input from user
        min_val: Minimum valid value (inclusive)
        max_val: Maximum valid value (inclusive)

    Returns:
        Integer choice value

    Raises:
        ValueError: If choice is not an integer or out of range
    """
    try:
        value = int(choice)
        if not (min_val <= value <= max_val):
            raise ValueError(
                f"Please enter a number between {min_val} and {max_val}"
            )
        return value
    except ValueError as e:
        if "invalid literal" in str(e):
            raise ValueError("Please enter a valid number")
        raise
