Запуск проекта командой:

docker compose up -d --build


http://localhost:8000/docs


alembic init alembic
alembic revision --autogenerate -m "Описание изменений"
alembic upgrade head
alembic downgrade -1


Примеры Json для добавления в БД:

{
  "name": "string",
  "email": "string",
    
}


Примеры Json для удаления в БД:

{
  "user_id: int": "user_id"
    
}

Примеры Json для изменения в БД:

{
  "user_id: int": "user_id"
    
},
{
  "name": "string",
  "email": "string",
    
}

Примеры Json для чтения (one) в БД:

{
  "user_id: int": "user_id"
    
}