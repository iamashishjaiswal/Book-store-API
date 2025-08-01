# 📚 FastAPI Books CRUD API

A simple CRUD API for managing books, built with **FastAPI** and **SQLite** using Python's standard `sqlite3` module.

---

## 🚀 Features

- Create, Read, Update, Delete books
- SQLite database (no external dependencies)
- Swagger UI auto-generated documentation
- Virtual environment setup
- Ready for local development & GitHub

---

## 🧑‍💻 Tech Stack

- [FastAPI](https://fastapi.tiangolo.com/)
- [SQLite3](https://www.sqlite.org/index.html)
- [Uvicorn](https://www.uvicorn.org/)
- Python 3.10+

---

## 📁 Project Structure

```
books-api-fastapi/
├── main.py             # FastAPI app
├── db.py               # DB connection & init logic
├── models.py           # Pydantic model for Book
├── schema.sql          # SQLite table schema
├── requirements.txt    # Dependencies
├── README.md           # Project documentation
└── .gitignore
```

---

## ⚙️ Setup Instructions

### 🔹 1. Clone the repository

```bash
git clone https://github.com/yourusername/books-api-fastapi.git
cd books-api-fastapi
```

### 🔹 2. Create a virtual environment

```bash
python -m venv venv
source venv/bin/activate       # Windows: venv\Scripts\activate
```

### 🔹 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 🔹 4. Run the server

```bash
uvicorn main:app --reload
```

Open in browser:
```
http://127.0.0.1:8000/docs
```

---

## 📘 API Endpoints

| Method | Endpoint         | Description         |
|--------|------------------|---------------------|
| GET    | `/books`         | Get all books       |
| GET    | `/books/{id}`    | Get book by ID      |
| POST   | `/books`         | Add a new book      |
| PUT    | `/books/{id}`    | Update a book       |
| DELETE | `/books/{id}`    | Delete a book       |

---

## 🧪 Example: Add a Book

### ✅ Via Swagger UI

Visit: [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)

Example JSON:
```json
{
  "title": "Clean Code",
  "author": "Robert C. Martin",
  "year": 2008
}
```

### ✅ Via `curl`

```bash
curl -X POST "http://127.0.0.1:8000/books" \
     -H "Content-Type: application/json" \
     -d '{"title": "Clean Code", "author": "Robert C. Martin", "year": 2008}'
```

---

## 🗃️ Database Schema

**schema.sql**
```sql
CREATE TABLE books (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    author TEXT NOT NULL,
    year INTEGER
);
```

---

## 🧾 License

MIT License — free to use, modify, and distribute.

---

## 👨‍💻 Author

Made with ❤️ using FastAPI  
[GitHub: iamashishjaiswal](https://github.com/iamashishjaiswal)
