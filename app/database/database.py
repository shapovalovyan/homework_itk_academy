from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker



from settings import Settings


settings = Settings()

db = settings.db_url

engine = create_engine(db)


Session = sessionmaker(bind=engine)





# Получение сессии БД
def get_db_session():
    session = Session()
    try:
        yield session
    finally:
        session.close()
    