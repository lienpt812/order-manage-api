# API Quản lý Đơn Hàng (Order Management API)

## Run locally
```
pip install -r requirements.txt
uvicorn app.main:app --reload
```

## API Docs
http://127.0.0.1:8000/docs

# Mục tiêu
Xây dựng API phục vụ:

    Website bán hàng
    App mobile đặt hàng
## Chức năng chính
### Sản phẩm (Products)

    GET /products → danh sách sản phẩm
    GET /products/{id} → chi tiết sản phẩm
    POST /products → thêm sản phẩm
    PUT /products/{id} → cập nhật
    DELETE /products/{id} → xoá
### Đơn hàng (Orders)

    POST /orders → tạo đơn hàng
    GET /orders → danh sách đơn
    GET /orders/{id} → chi tiết đơn
    PUT /orders/{id} → cập nhật trạng thái
    DELETE /orders/{id} → huỷ đơn
### Người dùng (Users)

    POST /register
    POST /login (JWT)
    GET /users/me
### Database gợi ý

    users (id, username, password)
    products (id, name, price)
    orders (id, user_id, total, status)
    order_items (order_id, product_id, quantity)
### Bảo mật

JWT Authentication
Phân quyền:

    Admin: quản lý sản phẩm
    User: đặt hàng