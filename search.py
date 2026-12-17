"""Exercise search in a single session with two books and a missing ID."""
import subprocess
import sys

exe = sys.argv[1] if len(sys.argv) > 1 else "./library"
session = "1\n12\nThe Hobbit\nJ. R. R. Tolkien\n1\n9\nEmma\nJane Austen\n3\n9\n3\n15\n0\n"
output = subprocess.run([exe], input=session, text=True, capture_output=True,
                        check=True, timeout=5).stdout
assert "9 | Emma | Jane Austen | Available" in output, output
assert "Book not found." in output, output
assert "12 | The Hobbit" not in output, output
print("PASS: matching ID and missing ID")
