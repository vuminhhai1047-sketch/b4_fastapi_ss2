
# input là:
# books = [
#     {"id": 1, "title": "Python Basic", "quantity": 12},
#     {"id": 2, "title": "FastAPI Beginner", "quantity": 3},
#     {"id": 3, "title": "Clean Code", "quantity": 5},
#     {"id": 4, "title": "Database Design", "quantity": 0},
#     {"id": 5, "title": "Web API Design", "quantity": 20}
# ]
# output là :
# {
#  "message": "Danh sách sách sắp hết hàng",
#  "data": [
#         {
#             "id": 2,
#             "title": "FastAPI Beginner",
#             "quantity": 3
#         },
#         {
#             "id": 3,
#             "title": "Clean Code",
#             "quantity": 5
#         },
#         {
#             "id": 4,
#             "title": "Database Design",
#             "quantity": 0
#         }
#     ]
# }
# Điều kiện để xác định sách sắp hết hàng là quantity <= 5
# 2 , Giải pháp
# Giải pháp 1 là cách bên dưới
# Giải pháp 2 là duyệt qua điều kiện là quantity > 5 thì mình sẽ bỏ qua và còn lại thì mình sẽ in ra
# 3 So sánh và lựa chọn giải pháp
#  Tiêu chí             | Vòng lặp `for` | List Comprehension |
#  Độ dễ hiểu           | -----         | ---                |
#  Độ ngắn gọn          | ---            | -----              |
#  Dễ xử lý bẫy dữ liệu | -----          | ---                |
#  Dễ bảo trì           | -----         | ----              |



from fastapi import FastAPI

app = FastAPI()

books = [
    {"id": 1, "title": "Python Basic", "quantity": 12},
    {"id": 2, "title": "FastAPI Beginner", "quantity": 3},
    {"id": 3, "title": "Clean Code", "quantity": 5},
    {"id": 4, "title": "Database Design", "quantity": 0},
    {"id": 5, "title": "Web API Design", "quantity": 20}
]

@app.get("/books/low-stock")
def get_low_stock_books():
    low_stock_books = []

    for book in books:
        if "quantity" not in book:
            continue

        if book["quantity"] < 0:
            continue

        if book["quantity"] <= 5:
            low_stock_books.append(book)

    if len(low_stock_books) == 0:
        return {
            "message": "Không có sách nào sắp hết hàng",
            "data": []
        }

    return {
        "message": "Danh sách sách sắp hết hàng",
        "data": low_stock_books
    }