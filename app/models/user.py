from sqlalchemy import Column, Integer, String
from database.database import engine
from database.base import Base



class User(Base):
    
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    email = Column(String, unique=True)


if __name__ == '__main__':
    # Создаем таблицы в БД
    Base.metadata.create_all(bind=engine)
