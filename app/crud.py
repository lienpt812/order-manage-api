from sqlalchemy.orm import Session

from . import models


def get_products(db: Session):
    return db.query(models.Product).all()


def get_product(db: Session, product_id: int):
    return db.query(models.Product).filter(models.Product.id == product_id).first()


def create_product(db: Session, name: str, price: float):
    product = models.Product(name=name, price=price)
    db.add(product)
    db.commit()
    db.refresh(product)
    return product


def update_product(db: Session, product_id: int, name: str | None = None, price: float | None = None):
    product = get_product(db, product_id)
    if not product:
        return None

    if name is not None:
        product.name = name
    if price is not None:
        product.price = price

    db.commit()
    db.refresh(product)
    return product


def delete_product(db: Session, product_id: int):
    product = get_product(db, product_id)
    if not product:
        return None

    db.delete(product)
    db.commit()
    return product


def get_orders(db: Session):
    return db.query(models.Order).all()


def get_order(db: Session, order_id: int):
    return db.query(models.Order).filter(models.Order.id == order_id).first()


def create_order(db: Session, user_id: int, total: float, status: str = "pending"):
    order = models.Order(user_id=user_id, total=total, status=status)
    db.add(order)
    db.commit()
    db.refresh(order)
    return order


def update_order_status(db: Session, order_id: int, status: str):
    order = get_order(db, order_id)
    if not order:
        return None

    order.status = status
    db.commit()
    db.refresh(order)
    return order


def delete_order(db: Session, order_id: int):
    order = get_order(db, order_id)
    if not order:
        return None

    db.delete(order)
    db.commit()
    return order


def get_order_items(db: Session, order_id: int):
    return db.query(models.Order_Item).filter(models.Order_Item.order_id == order_id).all()


def create_order_item(db: Session, order_id: int, product_id: int, quantity: int):
    order_item = models.Order_Item(order_id=order_id, product_id=product_id, quantity=quantity)
    db.add(order_item)
    db.commit()
    db.refresh(order_item)
    return order_item


def get_user_by_username(db: Session, username: str):
    return db.query(models.User).filter(models.User.username == username).first()


def create_user(db: Session, username: str, password: str, is_admin: bool = False):
    user = models.User(username=username, password=password, is_admin=is_admin)
    db.add(user)
    db.commit()
    db.refresh(user)
    return user