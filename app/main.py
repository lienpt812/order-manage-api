from fastapi import FastAPI, Depends, HTTPException
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session
from . import models, database, crud, schemas
from .dependencies import get_db
from .auth import create_access_token, decode_access_token

models.Base.metadata.create_all(bind=database.engine)

app = FastAPI(title="Order Management API")
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/login")


def get_current_user(token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)):
    payload = decode_access_token(token)
    if not payload:
        raise HTTPException(status_code=401, detail="Invalid or expired token")

    username = payload.get("sub")
    if not username:
        raise HTTPException(status_code=401, detail="Invalid token payload")

    user = crud.get_user_by_username(db, username)
    if not user:
        raise HTTPException(status_code=401, detail="User not found")
    return user


def require_admin(current_user=Depends(get_current_user)):
    if not current_user.is_admin:
        raise HTTPException(status_code=403, detail="Admin privileges required")
    return current_user


@app.get("/")
def health_check():
    return {"message": "Order Management API is running"}

@app.get("/products", response_model=list[schemas.Product])
def read_products(db: Session = Depends(get_db)):
    return crud.get_products(db)

@app.get("/products/{id}", response_model=schemas.Product)
def read_product(id: int, db: Session = Depends(get_db)):
    product = crud.get_product(db, id)
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    return product

@app.post("/products", response_model=schemas.Product)
def add_product(
    product: schemas.ProductBase,
    db: Session = Depends(get_db),
    current_user=Depends(require_admin),
):
    return crud.create_product(db, name=product.name, price=product.price)

@app.put("/products/{id}", response_model=schemas.Product)
def update_product(
    id: int,
    name: str | None = None,
    price: float | None = None,
    db: Session = Depends(get_db),
    current_user=Depends(require_admin),
):
    product = crud.update_product(db, id, name=name, price=price)
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    return product


@app.delete("/products/{id}", response_model=schemas.Product)
def remove_product(
    id: int,
    db: Session = Depends(get_db),
    current_user=Depends(require_admin),
):
    product = crud.delete_product(db, id)
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    return product


@app.get("/orders", response_model=list[schemas.Order])
def read_orders(db: Session = Depends(get_db)):
    return crud.get_orders(db)


@app.get("/orders/{id}", response_model=schemas.Order)
def read_order(id: int, db: Session = Depends(get_db)):
    order = crud.get_order(db, id)
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")
    return order


@app.post("/orders", response_model=schemas.Order)
def add_order(order: schemas.OrderBase, db: Session = Depends(get_db)):
    return crud.create_order(db, user_id=order.user_id, total=order.total, status=order.status)


@app.put("/orders/{id}", response_model=schemas.Order)
def change_order_status(id: int, status: str, db: Session = Depends(get_db)):
    order = crud.update_order_status(db, order_id=id, status=status)
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")
    return order


@app.delete("/orders/{id}", response_model=schemas.Order)
def remove_order(id: int, db: Session = Depends(get_db)):
    order = crud.delete_order(db, id)
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")
    return order


@app.get("/orders/{order_id}/items", response_model=list[schemas.OrderItem])
def read_order_items(order_id: int, db: Session = Depends(get_db)):
    return crud.get_order_items(db, order_id)


@app.post("/orders/{order_id}/items", response_model=schemas.OrderItem)
def add_order_item(order_id: int, item: schemas.OrderItemBase, db: Session = Depends(get_db)):
    return crud.create_order_item(
        db,
        order_id=order_id,
        product_id=item.product_id,
        quantity=item.quantity,
    )


@app.post("/register", response_model=schemas.User)
def register(user: schemas.UserBase, db: Session = Depends(get_db)):
    existing_user = crud.get_user_by_username(db, user.username)
    if existing_user:
        raise HTTPException(status_code=400, detail="Username already exists")
    return crud.create_user(
        db,
        username=user.username,
        password=user.password,
        is_admin=user.is_admin,
    )


@app.post("/login")
def login(username: str, password: str, db: Session = Depends(get_db)):
    user = crud.get_user_by_username(db, username)
    if not user or user.password != password:
        raise HTTPException(status_code=401, detail="Invalid username or password")

    token = create_access_token({"sub": user.username, "is_admin": user.is_admin})
    return {"access_token": token, "token_type": "bearer"}


@app.get("/users/me", response_model=schemas.User)
def read_current_user(current_user=Depends(get_current_user)):
    return current_user