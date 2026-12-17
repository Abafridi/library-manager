#include <algorithm>
#include <iostream>
#include <sstream>
#include <string>
#include <vector>

struct Book {
    int id;
    std::string title;
    std::string author;
    bool available = true;
};

using Catalogue = std::vector<Book>;

bool readText(const std::string& prompt, std::string& value) {
    while (std::cout << prompt && std::getline(std::cin, value)) {
        const auto first = value.find_first_not_of(" \t\r");
        if (first != std::string::npos) {
            value = value.substr(first, value.find_last_not_of(" \t\r") - first + 1);
            return true;
        }
        std::cout << "Please enter a non-empty value.\n";
    }
    return false;
}

bool readNumber(const std::string& prompt, int minimum, int& value) {
    std::string line;
    while (readText(prompt, line)) {
        std::istringstream input(line);
        char extra;
        if ((input >> value) && value >= minimum && !(input >> extra)) {
            return true;
        }
        std::cout << "Enter a whole number of at least " << minimum << ".\n";
    }
    return false;
}

auto findById(Catalogue& books, int id) {
    return std::find_if(books.begin(), books.end(),
                        [id](const Book& book) { return book.id == id; });
}

void printBook(const Book& book) {
    std::cout << book.id << " | " << book.title << " | " << book.author
              << " | " << (book.available ? "Available" : "Issued") << '\n';
}

void searchBook(Catalogue& books) {
    int id;
    if (!readNumber("Search ID: ", 1, id)) {
        return;
    }
    const auto book = findById(books, id);
    if (book == books.end()) {
        std::cout << "Book not found.\n";
    } else {
        printBook(*book);
    }
}

void addBook(Catalogue& books) {
    Book book{};
    if (!readNumber("Book ID: ", 1, book.id)) {
        return;
    }
    if (findById(books, book.id) != books.end()) {
        std::cout << "That ID already exists.\n";
        return;
    }
    if (readText("Title: ", book.title) && readText("Author: ", book.author)) {
        books.push_back(book);
        std::cout << "Book added.\n";
    }
}

void displayAll(const Catalogue& books) {
    if (books.empty()) {
        std::cout << "The catalogue is empty.\n";
        return;
    }
    std::cout << "ID | Title | Author | Status\n";
    for (const auto& book : books) {
        printBook(book);
    }
}

enum class Action { Issue, Return };

void changeLoan(Catalogue& books, Action action) {
    const bool returning = action == Action::Return;
    int id;
    if (!readNumber(returning ? "Return ID: " : "Issue ID: ", 1, id)) {
        return;
    }
    const auto book = findById(books, id);
    if (book == books.end()) {
        std::cout << "Book not found.\n";
        return;
    }
    if (book->available == returning) {
        std::cout << (returning ? "Book is already available.\n"
                                : "Book is already issued.\n");
        return;
    }
    book->available = returning;
    std::cout << (returning ? "Book returned.\n" : "Book issued.\n");
}

int main() {
    Catalogue books;
    int choice;
    while (std::cin) {
        std::cout << "\nLibrary Manager\n"
                  << "1. Add book\n"
                  << "2. Display all books\n"
                  << "3. Search by ID\n"
                  << "4. Issue book\n"
                  << "5. Return book\n"
                  << "0. Exit\n";
        if (!readNumber("Choice: ", 0, choice)) {
            break;
        }

        switch (choice) {
            case 1: addBook(books); break;
            case 2: displayAll(books); break;
            case 3: searchBook(books); break;
            case 4: changeLoan(books, Action::Issue); break;
            case 5: changeLoan(books, Action::Return); break;
            case 0: std::cout << "Goodbye.\n"; return 0;
            default: std::cout << "Unknown menu option.\n";
        }
    }
    return 0;
}
