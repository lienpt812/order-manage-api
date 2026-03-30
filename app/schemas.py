from pydantic import BaseModel

class UserBase(BaseModel):
    username: str
    password: str
    is_admin: bool

class User(UserBase):
    id: int

    class Config:
        orm_mode = True

class ProductBase(BaseModel):
    name: str
    price: float

class Product(ProductBase):
    id: int

    class Config:
        orm_mode = True

class OrderBase(BaseModel):
    user_id: int
    total: float
    status: str

class Order(OrderBase):
    id: int

    class Config:
        orm_mode = True

class OrderItemBase(BaseModel):
    order_id: int
    product_id: int
    quantity: int

class OrderItem(OrderItemBase):

    class Config:
        orm_mode = True