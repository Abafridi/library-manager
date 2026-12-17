"""Check the loan state and repeated-operation guards."""
import subprocess
import sys

exe = sys.argv[1] if len(sys.argv) > 1 else "./library"
session = "1\n9\nEmma\nJane Austen\n4\n9\n4\n9\n2\n5\n9\n5\n9\n2\n0\n"
output = subprocess.run([exe], input=session, text=True, capture_output=True,
                        check=True, timeout=5).stdout
for expected in ["Book issued.", "Book is already issued.",
                 "9 | Emma | Jane Austen | Issued", "Book returned.",
                 "Book is already available.", "9 | Emma | Jane Austen | Available"]:
    assert expected in output, output
    output = output.split(expected, 1)[1]
print("PASS: issue, return and repeated operations")
