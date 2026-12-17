"""Run menu-level cases against a compiled Library Manager executable."""
import subprocess
import sys

EXE = sys.argv[1] if len(sys.argv) > 1 else "./library"
EMMA = "1\n9\nEmma\nJane Austen\n"
HOBBIT = "1\n12\nThe Hobbit\nJ. R. R. Tolkien\n"


def run_case(name, keys, *expected, absent=()):
    result = subprocess.run([EXE], input=keys, text=True, capture_output=True,
                            check=True, timeout=5)
    remaining = result.stdout
    for fragment in expected:
        if fragment not in remaining:
            raise AssertionError(f"{name} missing {fragment!r}\n{result.stdout}")
        remaining = remaining.split(fragment, 1)[1]
    for fragment in absent:
        if fragment in result.stdout:
            raise AssertionError(f"{name} has {fragment!r}\n{result.stdout}")
    print("PASS", name)


if __name__ == "__main__":
    run_case("exit", "0\n", "Goodbye.")
    run_case("empty catalogue", "2\n0\n", "The catalogue is empty.")
    run_case("add and display", EMMA + HOBBIT + "2\n0\n",
             "Book added.", "Book added.", "9 | Emma | Jane Austen | Available",
             "12 | The Hobbit | J. R. R. Tolkien | Available")
    run_case("duplicate ID", EMMA + "1\n9\n2\n0\n",
             "That ID already exists.", "9 | Emma | Jane Austen | Available")
    run_case("search target", EMMA + HOBBIT + "3\n12\n0\n",
             "12 | The Hobbit", absent=("9 | Emma",))
    run_case("unknown ID", "3\n9\n4\n9\n5\n9\n0\n", *["Book not found."] * 3)
    run_case("issue and search", EMMA + "4\n9\n3\n9\n0\n",
             "Book issued.", "9 | Emma | Jane Austen | Issued")
    run_case("repeat issue", EMMA + "4\n9\n4\n9\n0\n",
             "Book issued.", "Book is already issued.")
    run_case("return and list", EMMA + "4\n9\n5\n9\n2\n0\n",
             "Book returned.", "9 | Emma | Jane Austen | Available")
    run_case("repeat return", EMMA + "5\n9\n0\n", "Book is already available.")
    run_case("independent loans", EMMA + HOBBIT + "4\n12\n2\n0\n",
             "9 | Emma | Jane Austen | Available", "12 | The Hobbit | J. R. R. Tolkien | Issued")
    run_case("unknown menu option", "8\n0\n", "Unknown menu option.", "Goodbye.")
    run_case("bad IDs and blank fields", "1\n0\n-1\nabc\n9\n \nEmma\n\t\nJane Austen\n2\n0\n",
             *["Enter a whole number"] * 3, "non-empty", "non-empty", "9 | Emma | Jane Austen")
    run_case("EOF during entry", "1\n9\nEmma\n", "Author:", absent=("Book added.",))
    run_case("reject ID suffix", "1\n12abc\n9\nEmma\nJane Austen\n2\n0\n",
             "Enter a whole number", "9 | Emma | Jane Austen | Available",
             absent=("12 |",))
    run_case("reject decimal choice", "2.5\n0\n", "Enter a whole number", "Goodbye.",
             absent=("The catalogue is empty.",))
    run_case("overflow and whitespace", "99999999999999999999999\n 2  \n0\n",
             "Enter a whole number", "The catalogue is empty.")
