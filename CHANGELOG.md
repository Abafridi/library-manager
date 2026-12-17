# Changelog

## v1.2.1 — 17 December 2026

- Reject partial numeric input such as `12abc` and `2.5` instead of using the
  integer prefix. Allow surrounding whitespace and prompt again on errors.

## v1.2.0 — 17 December 2026

- Issue and return a book by ID. Reject repeated issues and returns.
- Keep search and display in sync with each loan.

## v1.1.0 — 17 December 2026

- Search by ID and show the matching book or a missing-book message.

## v1.0.0 — 17 December 2026

- Add books with unique positive IDs, titles and authors.
- List all books and show each book's availability.
