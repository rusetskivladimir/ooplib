import sqlite3
import tkinter as tk
from tkinter import messagebox

class Book:
    def __init__(self, id, title, author):
        self.id = id
        self.title = title
        self.author = author

    def __str__(self):
        return f'[ID: {self.id}]: {self.title} (Author: {self.author})'

class LibraryDB:
    def __init__(self, db_name):
        self.conn = sqlite3.connect('library.db')
        self.cursor = self.conn.cursor()
        self.create_table()

    def create_table(self):
        self.cursor.execute('''CREATE TABLE IF NOT EXISTS cls_books
        (id INTEGER PRIMARY KEY AUTOINCREMENT, title TEXT, author TEXT)
        ''')
        self.conn.commit()

    def add_book(self, title, author):
        self.cursor.execute('''INSERT INTO cls_books (title, author) VALUES (?,?)''', (title, author))
        self.conn.commit()

    def get_all_books(self):
        self.cursor.execute('''SELECT * FROM cls_books''')
        rows = self.cursor.fetchall()
        return [Book(row[0], row[1], row[2]) for row in rows]

    def delete_book(self, id):
        self.cursor.execute('''DELETE FROM cls_books WHERE id = ?''', (id,))
        self.conn.commit()

    def search_book(self, title):
        self.cursor.execute('''SELECT * FROM cls_books WHERE title = ?''', (title,))
        rows = self.cursor.fetchall()
        return [Book(row[0], row[1], row[2]) for row in rows]

    def change_book(self, change_id, title, author):
        self.cursor.execute('''UPDATE cls_books SET title = ?, author = ? WHERE id = ?''', (title, author, change_id))
        self.conn.commit()

    def write_to_txt(self):
        all_books = self.get_all_books()
        with open('cls_books.txt', mode='w', encoding='utf-8') as file:
            file.write('СПИСОК КНИГ В БИБЛИОТЕКЕ: \n')
            file.write('-' * 50 + '\n')
            for item in all_books:
                line = f'ID: {item.id} | {item.title} - {item.author}\n'
                file.write(line)

    def close(self):
        self.conn.close()

class LibraryGUI:
    def __init__(self, root, db):
        self.db = db
        self.root = root
        self.root.title('LibControl')
        self.listbox = tk.Listbox(root, bg='#1f1f1f', fg='#ededed', width=50)
        self.listbox.grid(row=0, column=2, rowspan= 3, padx=10, pady=5)
        self.update_list()
        self.root.configure(bg='#1f1f1f')

        tk.Label(root, text='Book title', bg='#1f1f1f', fg='#ededed').grid(row=0, column=0, padx=10, pady=5)
        self.entry_title = tk.Entry(root, bg='#333333', fg='white', insertbackground='white')
        self.entry_title.grid(row=0, column=1, padx=10, pady=5)

        tk.Label(root, text='Book author', bg='#1f1f1f', fg='#ededed').grid(row=1, column=0, padx=10, pady=5)
        self.entry_author = tk.Entry(root, bg='#333333', fg='white', insertbackground='white')
        self.entry_author.grid(row=1, column=1, padx=10, pady=5)

        self.add_btn = tk.Button(root, text='Add book', command=self.add_book_clicked)
        self.add_btn.grid(row=2, column=0, columnspan=2, pady=5)
        self.add_btn.config(bg='#4caf50', fg='white', font=('Arial', 10, 'bold'))

        self.del_btn = tk.Button(root, text='Delete book', command=self.delete_book_clicked)
        self.del_btn.grid(row=3, column=0, columnspan=2, pady=5)
        self.del_btn.config(bg='#f44336', fg='white', font=('Arial', 10, 'bold'))

    def update_list(self):
        self.listbox.delete(0, tk.END)
        books = self.db.get_all_books()
        for book in books:
            self.listbox.insert(tk.END, str(book))

    def add_book_clicked(self):
        title = self.entry_title.get()
        author = self.entry_author.get()

        if title and author:
            self.db.add_book(title, author)
            messagebox.showinfo('Success', f'Book {title} added successfully')
            self.entry_title.delete(0, tk.END)
            self.entry_author.delete(0, tk.END)
            self.update_list()
        else:
            messagebox.showerror('Error', 'Please fill all fields')

    def delete_book_clicked(self):
        selected = self.listbox.curselection()

        if selected:
            book_info = self.listbox.get(selected[0])
            book_id = book_info.split(']')[0].split(': ')[1]
            self.db.delete_book(int(book_id))
            messagebox.showinfo('Success', f'Book {book_id} deleted successfully')
            self.update_list()
        else:
            messagebox.showerror('Error', 'Please fill all fields')



db = LibraryDB('cls_books.db')
window = tk.Tk()
app = LibraryGUI(window, db)

window.mainloop()