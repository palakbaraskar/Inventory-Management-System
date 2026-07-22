\# 📦 Inventory Management System



A full-stack Inventory Management System built using \*\*FastAPI\*\* and \*\*React\*\*. This project helps manage inventory records through REST APIs with a clean user interface.



\## 🚀 Features



\- Add new products

\- View all products

\- Update product details

\- Delete products

\- RESTful API using FastAPI

\- Responsive React frontend

\- PostgreSQL database integration



\## 🛠️ Tech Stack



\### Backend

\- FastAPI

\- Python

\- SQLAlchemy

\- PostgreSQL

\- Uvicorn



\### Frontend

\- React.js

\- CSS

\- JavaScript



\## 📁 Project Structure



```

Inventory-Management-System/

│

├── backend/

│   ├── main.py

│   ├── models.py

│   ├── session.py

│   └── database\_model.py

│

├── frontend/

│   ├── src/

│   ├── public/

│   ├── package.json

│   └── package-lock.json

│

└── README.md

```



\## ⚙️ Installation



\### Clone Repository



```bash

git clone https://github.com/palakbaraskar/Inventory-Management-System.git

cd Inventory-Management-System

```



\### Backend



```bash

cd backend

pip install -r requirements.txt

uvicorn main:app --reload

```



\### Frontend



```bash

cd frontend

npm install

npm start

```



\## 📡 API Endpoints



| Method | Endpoint | Description |

|--------|----------|-------------|

| GET | /products | Get all products |

| POST | /products | Add a product |

| PUT | /products/{id} | Update a product |

| DELETE | /products/{id} | Delete a product |



\## 👩‍💻 Author



\*\*Palak Baraskar\*\*



GitHub: https://github.com/palakbaraskar



\---

⭐ If you found this project useful, consider giving it a star.

