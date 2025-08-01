from fastapi import FastAPI, HTTPException
from models import Book
from db import get_db_connection, init_db

app = FastAPI()

@app.on_event("startup")
def startup():
    init_db()

@app.get("/books")
def read_books():
    conn = get_db_connection()
    books = conn.execute("SELECT * FROM books").fetchall()
    conn.close()
    return [dict(book) for book in books]

@app.get("/books/{book_id}")
def read_book(book_id: int):
    conn = get_db_connection()
    book = conn.execute("SELECT * FROM books WHERE id = ?", (book_id,)).fetchone()
    conn.close()
    if book is None:
        raise HTTPException(status_code=404, detail="Book not found")
    return dict(book)

@app.post("/books", status_code=201)
def create_book(book: Book):
    conn = get_db_connection()
    conn.execute(
        "INSERT INTO books (title, author, year) VALUES (?, ?, ?)",
        (book.title, book.author, book.year)
    )
    conn.commit()
    conn.close()
    return {"message": "Book created successfully"}

@app.put("/books/{book_id}")
def update_book(book_id: int, book: Book):
    conn = get_db_connection()
    cursor = conn.execute(
        "UPDATE books SET title = ?, author = ?, year = ? WHERE id = ?",
        (book.title, book.author, book.year, book_id)
    )
    conn.commit()
    conn.close()
    if cursor.rowcount == 0:
        raise HTTPException(status_code=404, detail="Book not found")
    return {"message": "Book updated successfully"}

@app.delete("/books/{book_id}")
def delete_book(book_id: int):
    conn = get_db_connection()
    cursor = conn.execute("DELETE FROM books WHERE id = ?", (book_id,))
    conn.commit()
    conn.close()
    if cursor.rowcount == 0:
        raise HTTPException(status_code=404, detail="Book not found")
    return {"message": "Book deleted successfully"}
