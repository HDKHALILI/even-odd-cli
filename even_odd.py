import sys

EXIT_SUCCESS = 0
EXIT_ABORTED = 1


def get_int() -> int:
    """Prompt until a valid base-10 integer is entered and return it.

    Accepts optional leading/trailing whitespace, a '+' or '-' sign,
    Unicode decimal digits (including non-Latin numerals such as '٣'),
    and a single underscore between digits (e.g., '1_000').

    Prompt again if the input exceeds the maximum allowed digit count.

    Raises:
        EOFError: If the input ends before a valid integer is read.
    """

    max_digits = sys.get_int_max_str_digits()

    while True:
        user_input = input("Enter an integer: ")
        try:
            return int(user_input)
        except ValueError:
            cleaned_input = user_input.strip().lstrip("+-")
            if (
                max_digits > 0
                and cleaned_input.isdecimal()
                and len(cleaned_input) > max_digits
            ):
                print(
                    f"Integer is too large (max {max_digits} digits). "
                    "Please enter a smaller integer."
                )
            else:
                print("Invalid integer. Please enter a valid integer.")


def is_even(integer: int) -> bool:
    """Return True if the given integer is even, False otherwise."""
    return integer % 2 == 0


def main() -> int:
    """Get an integer and print whether it is 'even' or 'odd'.

    Returns 0 on success, or 1 after printing a message to stderr if
    input is interrupted or reaches EOF before a valid integer is read.
    """
    try:
        integer = get_int()
    except KeyboardInterrupt:
        print("\nProgram cancelled by user.", file=sys.stderr)
        return EXIT_ABORTED
    except EOFError:
        if sys.stdin.isatty():
            print("\nInput cancelled by the user.", file=sys.stderr)
        else:
            print(
                "\nError: Reached end of input without receiving a valid integer.",
                file=sys.stderr,
            )
        return EXIT_ABORTED

    print("even" if is_even(integer) else "odd")

    return EXIT_SUCCESS


if __name__ == "__main__":
    sys.exit(main())
