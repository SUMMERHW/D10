from fastapi import FastAPI
from database import engine, Base
from routers import book_router

# Khởi tạo tạo bảng trong CSDL
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Library Management API")

# Gắn Router từ package routers
app.include_router(book_router.router)