from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# Thay đổi cấu hình user/password phù hợp với MySQL Workbench của bạn
SQLALCHEMY_DATABASE_URL = "mysql+pymysql://root:password@127.0.0.1/library_management"

engine = create_engine(SQLALCHEMY_DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

# Hàm dependency cung cấp session cho Router
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()