# library_gui

## Project Description

This project is developed using **Python, Tkinter, and SQLite**. It provides a graphical user interface (GUI) for managing library books and includes a simple login system.

## Features

### Login System

* User Login
* User Sign Up
* Password Protection
* Success and Error Messages

### Library Management

* Add Book
* View Books
* Update Book Quantity
* Delete Book
* Store Data in SQLite Database

## Technologies Used

* Python
* Tkinter (GUI)
* SQLite (Database)

## Project Structure

```
Library-Management-System/
│
├── login.py
├── library.py
├── library.db
├── README.md
```

## How to Run

1. Install Python.
2. Download the project files.
3. Open the project folder.
4. Run the login program:

```bash
python login.py
```

or run the library management program:

```bash
python library.py
```

## Screens

### Login Page

* Username Entry
* Password Entry
* Login Button
* Sign Up Button

### Library Management Page

* Add Book
* View Books
* Update Book
* Delete Book

## Database

The project uses SQLite database.

Example Book Table:

| Book ID | Title  | Author | Quantity |
| ------- | ------ | ------ | -------- |
| 101     | Python | John   | 5        |
| 102     | Java   | David  | 3        |

## Future Improvements

* Book Issue and Return System
* Search Books
* Multiple User Accounts
* Admin Dashboard
* Password Encryption

## Author

Developed as a Python Tkinter and SQLite Mini Project.
