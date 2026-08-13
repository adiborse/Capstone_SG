# 📚 Library Management System

A full-stack Library Management System built using **FastAPI** for the backend and **Angular** for the frontend.

The system provides a simple and user-friendly interface for managing books, members, and book-issuing operations. It also exposes RESTful APIs for performing CRUD operations.

---

## ✨ Features

### 📖 Book Management

- Add new books
- View all books
- Delete books
- Manage book inventory

### 👥 Member Management

- Add new members
- View all members
- Manage member information

### 🔄 Issue Management

- Issue books to members
- View issued books
- Track issue status and return dates

---

## 🛠️ Tech Stack

| Technology | Purpose |
| --- | --- |
| FastAPI | Backend framework |
| SQLAlchemy | ORM |
| MySQL | Database |
| Pydantic | Data validation |
| Uvicorn | ASGI server |
| Angular | Frontend framework |
| TypeScript | Frontend development |
| Bootstrap | UI design |

---

## 📂 Project Structure

```text
LibraryManagementSystem
│
├── backend
│   ├── database
│   ├── models
│   ├── routers
│   ├── schemas
│   ├── requirements.txt
│   └── main.py
│
└── frontend
    ├── src
    │   ├── app
    │   │   ├── components
    │   │   │   ├── dashboard
    │   │   │   ├── books
    │   │   │   ├── members
    │   │   │   └── issues
    │   │   │
    │   │   ├── services
    │   │   ├── app.routes.ts
    │   │   └── app.config.ts
    │   │
    │   ├── styles.css
    │   └── main.ts
    │
    └── package.json
```

---

## 🗄️ Database Schema

### Books Table

| Field | Type |
| --- | --- |
| id | Integer |
| title | String |
| author | String |
| isbn | String |
| category | String |
| publication_year | Integer |
| quantity | Integer |
| available_quantity | Integer |

---

### Members Table

| Field | Type |
| --- | --- |
| id | Integer |
| name | String |
| email | String |
| phone | String |
| address | String |

---

### Issues Table

| Field | Type |
| --- | --- |
| id | Integer |
| book_id | Integer |
| member_id | Integer |
| issue_date | Date |
| return_date | Date |
| status | String |

---

## 🔌 REST API Endpoints

### Books

| Method | Endpoint |
| --- | --- |
| GET | `/books` |
| POST | `/books` |
| DELETE | `/books/{book_id}` |

---

### Members

| Method | Endpoint |
| --- | --- |
| GET | `/members` |
| POST | `/members` |

---

### Issues

| Method | Endpoint |
| --- | --- |
| GET | `/issues` |
| POST | `/issues` |

---

## ⚙️ Backend Setup

Clone the repository:

```bash
git clone https://github.com/adiborse/Capstone_SG.git
```

Move to the project directory:

```bash
cd LibraryManagementSystem
```

Move to the backend folder:

```bash
cd backend
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate the virtual environment:

```bash
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the FastAPI server:

```bash
uvicorn main:app --reload
```

Backend URL:

```text
http://127.0.0.1:8000
```

Swagger API documentation:

```text
http://127.0.0.1:8000/docs
```

---

## 🎨 Frontend Setup

Move to the frontend folder:

```bash
cd frontend
```

Install dependencies:

```bash
npm install
```

Run the Angular application:

```bash
ng serve
```

Frontend URL:

```text
http://localhost:4200
```

---

## 📸 Application Screens

- Dashboard
- Books Management
- Members Management
- Issues Management
- API Documentation

---

## 🚀 Future Enhancements

- Edit book details
- Search functionality
- Authentication and authorization
- Book return functionality
- Responsive UI improvements
- Dashboard analytics

---

## 👩‍💻 Author

**Aditi Borse**

Information Technology Engineering Student

GitHub: https://github.com/adiborse
