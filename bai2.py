from fastapi import FastAPI
app = FastAPI()
orders = [
    {"id": 1, "customer_name": "Nguyễn Văn An", "total": 250000, "status": "pending"},
    {"id": 2, "customer_name": "Trần Thị Bình", "total": 500000, "status": "paid"},
    {"id": 3, "customer_name": "Lê Văn Cường", "total": 150000, "status": "cancelled"},
    {"id": 4, "customer_name": "Phạm Thị Dung", "total": 320000, "status": "pending"}
]
VALID_STATUSES = ["pending", "paid", "cancelled"]
@app.get("/orders/status/{status}")
def get_orders_by_status(status: str):
    if status not in VALID_STATUSES:
        return {
            "message": "Trạng thái đơn hàng không hợp lệ"
        }
    filterred_orders = []
    for order in orders:
        if order["status"] == status:
            filterred_orders.append(order)
    return filterred_orders
# có, Path Parameter là {status}

# là status, dùng để nhận trạng thái đơn hàng từ URL

# biến status nhận giá trị "pending"

# API không sử dụng giá trị status để lọc đơn hàng mà trả về toàn bộ danh sách

# return orders