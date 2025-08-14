FROM python:3.12-slim

RUN groupadd -r groupfastapi && useradd -r -g groupfastapi userfastapi

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

RUN pip install --upgrade pip


WORKDIR /app


COPY requirements.txt /app

# Устанавливаем зависимости
RUN pip install -r requirements.txt


COPY . /app


USER userfastapi
# Команда для запуска сервера
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000", "--reload"]
