"""
Combined Access Rights Checker (View, Edit, Delete)

A single permission code stores three rights as bit flags:
    View = 1, Edit = 2, Delete = 4
For example, code 5 = 1 + 4 = View + Delete.

Each right is checked independently with a bitwise AND:
    (code & flag) != 0  means the right is granted.
Valid codes are 0 to 7 (all combinations of the three flags).
"""

PERMISSION_FLAGS = {"View": 1, "Edit": 2, "Delete": 4}
MAX_CODE = sum(PERMISSION_FLAGS.values())  # 7 = all rights


def has_permission(code, flag):
    """Return True if the given flag is set in the permission code."""
    return (code & flag) != 0


def main():
    try:
        code = int(input("Permission Code (0-7): "))
    except ValueError:
        print("Invalid input. Please enter a whole number.")
        return

    if not 0 <= code <= MAX_CODE:
        print(f"Invalid code. Permission code must be between 0 and {MAX_CODE}.")
        return

    results = [
        f"{right}: {'Yes' if has_permission(code, flag) else 'No'}"
        for right, flag in PERMISSION_FLAGS.items()
    ]
    print(f"Code {code} -> " + " | ".join(results))


if __name__ == "__main__":
    main()
