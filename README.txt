Library Manager v1.2.1
======================

Linux x86-64 release
Extract the ZIP, open a terminal in the extracted folder, then run

    chmod +x library
    ./library

Menu
    1   Add a book with a unique positive integer ID, title and author
    2   List the books and their current status
    3   Search by ID
    4   Issue an available book
    5   Return an issued book
    0   Exit

Try adding ID 9, title Emma, author Jane Austen. Issue ID 9, then search
for it. Its status will be Issued. Return it and list all books to see
Available again. Data is stored in memory and is cleared on exit.

Build from source
    Linux:   g++ -std=c++17 -O2 main.cpp -o library
    Windows: g++ -std=c++17 -O2 main.cpp -o library.exe

The Windows command requires a C++17 compiler such as MinGW-w64. Run
.\library.exe in PowerShell. The bundled Linux binary runs on Linux or
an x86-64 Linux installation under WSL. Source code is in the repository.
