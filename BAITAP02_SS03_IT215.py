from fastapi import FastAPI

app = FastAPI()

books = [
    {
        "id": 1,
        "title": "Python Basic",
        "author": "Lê Minh Thu",
        "category": "programming",
        "year": 2022,
        "is_available": True
    },
    {
        "id": 2,
        "title": "Web API Design",
        "author": "Phạm Lan Hồng",
        "category": "web",
        "year": 2021,
        "is_available": False
    },
    {
        "id": 3,
        "title": "Database System",
        "author": "Lê Minh Huyền",
        "category": "database",
        "year": 2020,
        "is_available": True
    },
    {
        "id": 4,
        "title": "Clean Code",
        "author": "Lê Ánh Linh",
        "category": "programming",
        "year": 2008,
        "is_available": False
    },
    {
        "id": 5,
        "title": "Computer Network",
        "author": "Vũ Hồng Vân",
        "category": "network",
        "year": 2019,
        "is_available": True
    }
]

# Lấy sách có thể mượn
@app.get ("/books/available")
def get_available_books ():
    available_books = [
        book for book in books
        if book["is_available"] == True
    ]
    return {
        "message": "Sách đang còn trong thư viện. Có thể mượn",
        "data": available_books
    }

# Lấy sách đang được mượn
@app.get ("/books/borrowed")
def get_borrowed_books ():
    borrowed_books = [
        book for book in books
        if book["is_available"] == False
    ]
    return {
        "message": "Sách đang được mượn. Vui lòng chọn sách khác",
        "data": borrowed_books
    }