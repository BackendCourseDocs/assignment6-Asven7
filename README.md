# 📚 Book API

<p align="center">
  <b>A Production-Ready RESTful API for Book Management</b><br>
  Built with FastAPI, PostgreSQL, and SQLAlchemy
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.11+-blue.svg" />
  <img src="https://img.shields.io/badge/FastAPI-0.110+-green.svg" />
  <img src="https://img.shields.io/badge/PostgreSQL-Database-blue.svg" />
</p>

---

## 🚀 Overview

**Book API** is a clean, scalable, and production-ready REST API for managing books with image upload support.

This project demonstrates:

- Clean backend architecture
- Secure environment configuration
- Database integration using ORM
- File upload handling
- Pagination and search optimization
- Production-level project structure

---

## ✨ Features

- ➕ Create books with image upload
- 🔍 Search books by title, author, or publisher
- 📄 Pagination support
- 🖼️ Static image serving
- 🐘 PostgreSQL integration
- ✅ Pydantic validation
- 🔐 Secure `.env` configuration
- 🧱 Clean modular architecture

---

## 🏗 Tech Stack

| Technology   | Purpose |
|-------------|----------|
| FastAPI     | Web framework |
| SQLAlchemy  | ORM |
| PostgreSQL  | Relational database |
| Pydantic    | Data validation |
| Uvicorn     | ASGI server |

---

# 📦 Installation & Setup

## 1️⃣ Clone Repository

```bash
git clone https://github.com/yourusername/book-api.git
cd book-api
```

---

## 2️⃣ Create Virtual Environment

```bash
python -m venv venv
```

Activate environment:

**Windows**
```bash
venv\Scripts\activate
```

**Linux / macOS**
```bash
source venv/bin/activate
```

---

## 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

# 🐘 Database Configuration

## Create PostgreSQL Database

Create a database named:

```
bookdb
```

---

## Configure Environment Variables

Copy example file:

```bash
cp .env.example .env
```

Edit `.env` file:

```
DATABASE_URL=postgresql://username:password@localhost:5432/bookdb
```

⚠️ Important:
- Never commit `.env`
- Never expose database credentials
- `.env` is already in `.gitignore`

---

# ▶️ Run the Application

```bash
uvicorn main:app --reload
```

Application will run at:

```
http://127.0.0.1:8000
```

---

# 📖 Interactive API Documentation

FastAPI automatically generates API docs:

- Swagger UI → http://127.0.0.1:8000/docs
- ReDoc → http://127.0.0.1:8000/redoc

---

# 📚 API Endpoints

---

## ➕ Create Book

**POST** `/books`

Upload a book with cover image.

### Form Data

| Field     | Type   | Required |
|-----------|--------|----------|
| title     | string | ✅ |
| author    | string | ✅ |
| publisher | string | ✅ |
| image     | file   | ✅ |

### Example Response

```json
{
  "success": true,
  "data": {
    "id": 1,
    "title": "Clean Code",
    "author": "Robert C. Martin",
    "publisher": "Prentice Hall",
    "image_url": "/images/book_1737058383.jpg",
    "created_at": "2026-01-15T10:30:00"
  }
}
```

---

## 🔍 Search Books

**GET** `/books/search`

### Query Parameters

| Parameter | Type | Default |
|-----------|------|---------|
| query     | string | required |
| page      | int | 1 |
| page_size | int | 10 (max 100) |

### Example

```
GET /books/search?query=python&page=1&page_size=10
```

---

## 📄 List All Books

**GET** `/books`

Returns all books stored in the database.

---

# 🗂 Project Structure

```
book-api/
│
├── main.py             # FastAPI application
├── database.py         # Database configuration
├── models.py           # SQLAlchemy models
├── requirements.txt
├── .env.example
├── .gitignore
├── README.md
└── uploads/            # Uploaded images (ignored by git)
```

---

# 🔐 Security Best Practices

- Environment-based configuration
- `.env` excluded from version control
- Upload folder ignored in Git
- No hard-coded credentials
- Database URL validation

---

# 🧪 Development Mode

Run with auto-reload:

```bash
uvicorn main:app --reload
```

Optional formatting:

```bash
pip install black
black .
```

---

# 📈 Future Improvements

- JWT Authentication
- Role-based authorization
- Docker containerization
- Unit testing with pytest
- CI/CD integration
- Cloud deployment support

---

# 👨‍💻 Author
Ali Ayouman  
GitHub: https://github.com/Asven7
