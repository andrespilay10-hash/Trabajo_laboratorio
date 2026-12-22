"""Practical work 4. Working with a two-dimensional array (variant 18)."""

import random

data = {"rows": 0, "cols": 0, "array": None}
TASKS = {}


def read_int(prompt, min_value=None, max_value=None):
    """Ask for an integer. Raise ValueError if the input is invalid."""
    try:
        value = int(input(prompt))
    except ValueError as exc:
        raise ValueError("Enter an integer.") from exc
    if min_value is not None and value < min_value:
        raise ValueError(f"The number must be at least {min_value}.")
    if max_value is not None and value > max_value:
        raise ValueError(f"The number must be at most {max_value}.")
    return value


def set_size():
    """Item 1: enter the array size (width and height)."""
    cols = read_int("Width (number of columns): ", 1)
    rows = read_int("Height (number of rows): ", 1)
    data["rows"], data["cols"] = rows, cols
    data["array"] = None
    print(f"Size set: {rows} rows x {cols} columns.")


def require_size():
    """Check that the array size has already been entered."""
    if data["rows"] == 0:
        raise ValueError("Enter the array size first (item 1).")


def create_manual():
    """Manual input: show the index of each element being entered."""
    array = []
    for i in range(data["rows"]):
        row = []
        for j in range(data["cols"]):
            row.append(read_int(f"Element [{i}][{j}]: "))
        array.append(row)
    data["array"] = array
    print("Array created.")


def create_auto():
    """Fill the array with random integers from 0 to 100 inclusive."""
    data["array"] = [[random.randint(0, 100) for _ in range(data["cols"])]
                     for _ in range(data["rows"])]
    print("Array created.")


def create_array():
    """Item 2: create the array (manually, automatically, back)."""
    require_size()
    print("1. Manually")
    print("2. Automatically")
    print("3. Back")
    choice = input("Choose: ").strip()
    if choice == "1":
        create_manual()
    elif choice == "2":
        create_auto()
    elif choice != "3":
        raise ValueError("Choose 1, 2 or 3.")


def require_array():
    """Check that the array has already been created."""
    if data["array"] is None:
        raise ValueError("Create the array first (item 2).")


def print_array(array):
    """Print the two-dimensional array row by row."""
    for row in array:
        print(" ".join(f"{x:5}" for x in row))


def show_array():
    """Item 3: show the created array."""
    require_array()
    print_array(data["array"])


def task_a(array):
    """Sum of the elements whose row and column indices are both odd."""
    total = 0
    for i, row in enumerate(array):
        for j, value in enumerate(row):
            if i % 2 == 1 and j % 2 == 1:
                total += value
    print("Sum of elements with both odd indices:", total)


TASKS["a"] = ("Sum of elements with both odd indices", task_a)


def task_b(array):
    """Sum of the anti-diagonal and product of the main diagonal."""
    size = len(array)
    if any(len(row) != size for row in array):
        raise ValueError("The array must be square to use diagonals.")
    anti_sum = sum(array[i][size - 1 - i] for i in range(size))
    main_product = 1
    for i in range(size):
        main_product *= array[i][i]
    print("Sum of the anti-diagonal:", anti_sum)
    print("Product of the main diagonal:", main_product)


TASKS["b"] = ("Sum of the anti-diagonal and product of the main diagonal",
              task_b)


def task_c(array):
    """Count of positive elements above the main diagonal."""
    count = 0
    for i, row in enumerate(array):
        for j, value in enumerate(row):
            if j > i and value > 0:
                count += 1
    print("Positive elements above the main diagonal:", count)


TASKS["c"] = ("Count of positive elements above the main diagonal", task_c)


def task_d(array):
    """Row with the largest sum of elements."""
    sums = [sum(row) for row in array]
    index = sums.index(max(sums))
    print(f"Row with the largest sum: index {index}, sum {sums[index]}")
    print("Row:", array[index])


TASKS["d"] = ("Row with the largest sum of elements", task_d)


def task_e(array):
    """Replace elements less than the sum of the first row with that sum."""
    limit = sum(array[0])
    for i, row in enumerate(array):
        for j, value in enumerate(row):
            if value < limit:
                array[i][j] = limit
    print("Sum of the first row:", limit)
    print_array(array)


TASKS["e"] = ("Replace elements less than the sum of the first row "
              "with that sum", task_e)


def functions_menu():
    """Item 4: functions submenu (a-e) with a Back item."""
    require_array()
    while True:
        print("\n--- Functions ---")
        for letter, (description, _) in TASKS.items():
            print(f"{letter}) {description}")
        print("0) Back")
        choice = input("Choose a function: ").strip().lower()
        if choice == "0":
            return
        if choice not in TASKS:
            print("Invalid item.")
            continue
        try:
            TASKS[choice][1](data["array"])
        except ValueError as error:
            print("Error:", error)


def print_menu():
    """Print the main menu."""
    print("\n===== Menu =====")
    print("1. Enter array size")
    print("2. Create array")
    print("3. Show array")
    print("4. Run functions")
    print("5. Exit")


def main():
    """Main loop of the program: show the menu and run the chosen item."""
    while True:
        print_menu()
        choice = input("Choose an item: ").strip()
        try:
            if choice == "1":
                set_size()
            elif choice == "2":
                create_array()
            elif choice == "3":
                show_array()
            elif choice == "4":
                functions_menu()
            elif choice == "5":
                print("Program finished.")
                break
            else:
                print("Invalid item. Choose from 1 to 5.")
        except ValueError as error:
            print("Input error:", error)


if __name__ == "__main__":
    main()
