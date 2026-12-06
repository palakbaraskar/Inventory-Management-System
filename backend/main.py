from fastapi import Depends, FastAPI, HTTPException
from models import Product
from session import SessionLocal, engine
import database_model
from sqlalchemy.orm import Session
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
        "http://127.0.0.1:3000"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

database_model.Base.metadata.create_all(bind=engine)

@app.get("/")
def greet():
    return {"message": "Hello, welcome to our application!"}

products = [
    Product(id=1, name="Laptop", description="Electronics", price=10.99, quantity=100),
    Product(id=2, name="IPAD", description="Electronics", price=1000, quantity=10),
    Product(id=3, name="Mobile", description="Electronics", price=1099, quantity=90),
    Product(id=4, name="Tablet", description="Electronics", price=1299, quantity=100)
]

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def initdb():
    db = SessionLocal()
    count = db.query(database_model.Product).count()

    if count == 0:
        for product in products:
            db.add(database_model.Product(**product.model_dump()))
        db.commit()

    db.close()

initdb()

@app.get("/products")
def get_all_products(db: Session = Depends(get_db)):
    db_products = db.query(database_model.Product).all()
    return db_products


@app.get("/products/{id}")
def get_product_by_id(id: int, db: Session = Depends(get_db)):
    db_product = db.query(database_model.Product).filter(
        database_model.Product.id == id
    ).first()

    if not db_product:
        raise HTTPException(status_code=404, detail="Product not found")

    return db_product


@app.post("/products")
def add_product(product: Product, db: Session = Depends(get_db)):
    new_product = database_model.Product(**product.model_dump())

    db.add(new_product)
    db.commit()
    db.refresh(new_product)

    return new_product


@app.put("/products/{id}")
def update_product(id: int, product: Product, db: Session = Depends(get_db)):
    db_product = db.query(database_model.Product).filter(
        database_model.Product.id == id
    ).first()

    if not db_product:
        raise HTTPException(status_code=404, detail="Product not found")

    db_product.name = product.name
    db_product.description = product.description
    db_product.price = product.price
    db_product.quantity = product.quantity

    db.commit()
    db.refresh(db_product)

    return db_product


@app.delete("/products/{id}")
def delete_product(id: int, db: Session = Depends(get_db)):
    db_product = db.query(database_model.Product).filter(
        database_model.Product.id == id
    ).first()

    if not db_product:
        raise HTTPException(status_code=404, detail="Product not found")

    db.delete(db_product)
    db.commit()
    return {"message": "Product deleted successfully"}