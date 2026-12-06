# 📦 Inventory Management System

A full-stack inventory management app built with **FastAPI**, **PostgreSQL** and **React**. It exposes a REST API for managing products and comes with a React UI to add, edit, delete and search them.

## 🚀 Features

- Add, view, update and delete products (full CRUD)
- Look up a single product by ID
- Search products by name in the UI
- Request validation with Pydantic (invalid data returns `422`)
- Proper HTTP errors (`404` when a product is not found)
- PostgreSQL storage via SQLAlchemy ORM
- Database credentials kept in environment variables (`.env`)
- Automated tests with pytest (11 tests, run on an isolated SQLite database)
- Interactive API docs with Swagger UI

## 🛠️ Tech Stack

**Backend:** Python, FastAPI, SQLAlchemy, Pydantic, PostgreSQL, Uvicorn
**Frontend:** React.js, JavaScript, CSS
**Testing:** pytest, httpx

## 📁 Project Structure

```
Inventory-Management-System/
├── backend/
│   ├── main.py              # FastAPI app and routes
│   ├── models.py            # Pydantic schemas
│   ├── database_model.py    # SQLAlchemy models
│   ├── session.py           # DB engine and session
│   ├── test_main.py         # pytest tests
│   ├── requirements.txt
│   └── .env.example         # sample environment file
├── frontend/
│   ├── src/
│   ├── public/
│   └── package.json
└── README.md
```

## ⚙️ Getting Started

### Prerequisites

- Python 3.10+
- Node.js and npm
- PostgreSQL installed and running

### 1. Clone the repository

```bash
git clone https://github.com/palakbaraskar/Inventory-Management-System.git
cd Inventory-Management-System
```

### 2. Backend setup

```bash
cd backend
pip install -r requirements.txt
```

Create a `.env` file in the `backend` folder (use `.env.example` as a template):

```
DATABASE_URL=postgresql://postgres:your_password@localhost:5432/postgres
```

> If your password contains special characters, URL-encode them (for example `@` becomes `%40`).

Start the server:

```bash
uvicorn main:app --reload
```

The API runs at `http://127.0.0.1:8000`. Tables are created automatically, and a few sample products are added on the first run.

Interactive docs: `http://127.0.0.1:8000/docs`

### 3. Frontend setup

Open a second terminal:

```bash
cd frontend
npm install
npm start
```

The app opens at `http://localhost:3000`.

## 📡 API Endpoints

| Method | Endpoint          | Description                          |
|--------|-------------------|--------------------------------------|
| GET    | `/products`       | Get all products                     |
| GET    | `/products/{id}`  | Get a product by ID (404 if missing) |
| POST   | `/products`       | Add a new product                    |
| PUT    | `/products/{id}`  | Update a product (404 if missing)    |
| DELETE | `/products/{id}`  | Delete a product (404 if missing)    |

**Example request body (POST / PUT):**

```json
{
  "name": "Keyboard",
  "description": "Electronics",
  "price": 49.99,
  "quantity": 20
}
```

## 🧪 Running Tests

```bash
cd backend
pip install -r requirements.txt
python -m pytest -v
```

The tests use a separate SQLite database (`test.db`), so your PostgreSQL data is never touched. They cover CRUD operations, 404 handling and input validation.

## 📸 Screenshots

<!-- Add screenshots here, for example:
![Swagger UI](screenshots/swagger.png)
![Inventory UI](screenshots/ui.png)
-->

## 🔮 Future Improvements

- User authentication (JWT)
- Docker and docker-compose setup
- Database migrations with Alembic
- Deployment with a live demo

## 👩‍💻 Author

**Palak Baraskar**
GitHub: [@palakbaraskar](https://github.com/palakbaraskar)
