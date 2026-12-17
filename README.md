# Library Manager

A C++17 console program for managing a small collection of books. Each record
has an ID, title, author and availability. The catalogue lasts for one session.

## Inspect the Git history

The [Git bundle](library-manager.bundle) contains the original 11 commits,
four branches and four annotated version tags. The GitHub file view is a
snapshot of v1.2.1. To inspect the original merges and tags, download the
bundle with the **Download raw file** button and run the following commands.

```sh
git clone library-manager.bundle library-history
cd library-history
git branch -a
git tag -n
git log --oneline --graph --all
```

[View the original Git graph](history.png) · [Download the Linux ZIP](library-manager-v1.2.1-linux-x86_64.zip)

## Build

Use a C++17 compiler. From the project folder, run the following commands.

```sh
g++ -std=c++17 -O2 -Wall -Wextra -pedantic main.cpp -o library
./library
```

On Windows with MinGW-w64, use the following PowerShell commands.

```powershell
g++ -std=c++17 -O2 -Wall -Wextra -pedantic main.cpp -o library.exe
.\library.exe
```

## Menu

Use **1** to add a book, **2** to list the catalogue and **0** to quit.
IDs must be unique positive integers. A title and an author can include spaces.
New books are available immediately. Exiting clears the catalogue.

Use **3** to search by ID. For example, add Emma by Jane Austen as ID 9,
then choose 3 and enter 9. Searching for an unused ID reports a missing book.

Use **4** to issue an available book or **5** to return an issued one.
Enter the book ID when prompted. A repeat issue or return leaves the record
unchanged. Use **2** or **3** to check its status.

## Merge and tests

Both feature branches started at v1.0.0. After search was merged, Git found
two overlapping edits in main.cpp during the issue/return merge. The
[conflict](conflict.png) and [resolution](resolved.png) show why
both the menu and the switch needed to retain options 3, 4 and 5.

From this GitHub snapshot, build the program and run these tests with Python 3.
In a clone of the bundle, the same test files are in the tests directory.
On Windows, replace `./library` with `.\library.exe` and use `py` if needed.

```sh
python3 search.py ./library
python3 loans.py ./library
python3 regression.py ./library
```

## Releases

| Tag | Change |
| --- | --- |
| v1.0.0 | Add books and display the catalogue |
| v1.1.0 | Find a book by ID |
| v1.2.0 | Issue and return books |
| v1.2.1 | Reject numbers with trailing characters |

The [change log](CHANGELOG.md) records each version. To build the Linux
release archive, run the following commands on x86-64 Linux with the static
C++ libraries and the zip utility installed.

```sh
g++ -std=c++17 -O2 -static -s main.cpp -o library
zip library-manager-v1.2.1-linux-x86_64.zip library README.txt CHANGELOG.md
```

## Reflection

### Why use separate branches?

Search reads records. Issuing and returning a book change a record. Starting
both branches at v1.0.0 let me test the lookup independently of the loan rules.
For example, I could confirm that looking for ID 9 returned only Emma before
asking whether the same search showed Issued after a loan. This also gave me
a working search release to compare against after merging the second branch.

### What did the merge teach me?

Both branches added lines after option 2. Git flagged two places in main.cpp,
the printed menu and the switch statement. Choosing just one side would have
removed either search or both loan operations. I kept 3 for search, 4 for issue
and 5 for return in both places. The most useful check was to issue a book,
look it up, return it and list the catalogue. That single sequence exercised
the two features together and checked that both views used the same record.

### What do the version numbers mean?

A major version changes when an existing interface becomes incompatible. A
minor version adds compatible functionality. A patch corrects existing
behaviour. The first working menu was v1.0.0. Search and loans raised the
minor number to 1 and then 2 while keeping the old choices. I used v1.2.1
for the input fix because a value such as 12abc had been accepted as 12.
The fix enforces the original rule for IDs without changing any menu number.
