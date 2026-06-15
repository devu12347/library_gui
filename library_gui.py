import sqlite3
import tkinter as tk
from tkinter import messagebox

conn = sqlite3.connect("library.db")
cursor = conn.cursor()


# ---------------- FUNCTIONS ----------------

def add_book():

    book_id = book_id_entry.get()
    title = title_entry.get()
    author = author_entry.get()
    quantity = quantity_entry.get()

    cursor.execute(
        "INSERT INTO Book VALUES(?,?,?,?)",
        (book_id, title, author, quantity)
    )

    conn.commit()
    messagebox.showinfo("Success", "Book Added Successfully")


def view_books():

    cursor.execute("SELECT * FROM Book")
    rows = cursor.fetchall()

    for row in rows:
        text = f"ID: {row[0]} | Title: {row[1]} | Author: {row[2]} | Qty: {row[3]}"
        tk.Label(root, text=text).pack()


def delete_book():

    book_id = delete_entry.get()

    cursor.execute(
        "DELETE FROM Book WHERE book_id=?",
        (book_id,)
    )

    conn.commit()
    messagebox.showinfo("Success", "Book Deleted Successfully")


def update_book():

    book_id = update_id_entry.get()
    new_quantity = update_qty_entry.get()

    cursor.execute(
        "UPDATE Book SET quantity=? WHERE book_id=?",
        (new_quantity, book_id)
    )

    conn.commit()
    messagebox.showinfo("Success", "Book Updated Successfully")


# ---------------- MAIN WINDOW ----------------

root = tk.Tk()
root.title("Library Management System")
root.geometry("500x600")


tk.Label(root, text="Library Management System",
         font=("Arial", 16)).pack(pady=20)


# ---------------- ADD BOOK ----------------

tk.Label(root, text="Book ID").pack()
book_id_entry = tk.Entry(root)
book_id_entry.pack()

tk.Label(root, text="Title").pack()
title_entry = tk.Entry(root)
title_entry.pack()

tk.Label(root, text="Author").pack()
author_entry = tk.Entry(root)
author_entry.pack()

tk.Label(root, text="Quantity").pack()
quantity_entry = tk.Entry(root)
quantity_entry.pack()

tk.Button(root, text="Add Book", command=add_book).pack(pady=5)


# ---------------- VIEW BOOKS ----------------

tk.Button(root, text="View Books", command=view_books).pack(pady=5)


# ---------------- DELETE BOOK ----------------

tk.Label(root, text="Enter Book ID to Delete").pack()
delete_entry = tk.Entry(root)
delete_entry.pack()

tk.Button(root, text="Delete Book", command=delete_book).pack(pady=5)


# ---------------- UPDATE BOOK ----------------

tk.Label(root, text="Enter Book ID").pack()
update_id_entry = tk.Entry(root)
update_id_entry.pack()

tk.Label(root, text="Enter New Quantity").pack()
update_qty_entry = tk.Entry(root)
update_qty_entry.pack()

tk.Button(root, text="Update Book", command=update_book).pack(pady=5)


root.mainloop()