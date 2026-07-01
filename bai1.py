from fastapi import FastAPI
app = FastAPI()
products = [
    {"id": 1, "name": "Laptop Dell", "price": 15000000},
    {"id": 2, "name": "Chuột Logitech", "price": 350000},
    {"id": 3, "name": "Bàn phím cơ", "price": 1200000}
]
@app.get("/products/{product_id}")
def get_product_detail(product_id: int):
   for product in products:
       if product["id"] == product_id:
           return product
   return {
       "message": "Không tìm thấy sản phẩm"
   }
# route được khai báo là đường dẫn cố định /products/product_id, 
# không phải Path Parameter nên FastAPI không nhận /products/1

# @app.get("/products/product_id")

# tên biến không được đặt trong dấu {} nên FastAPI hiểu đó là chuỗi cố định

# @app.get("/products/{product_id}")