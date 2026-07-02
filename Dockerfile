# Берем легкий образ Python
FROM python:3.11-slim

# Создаем внутри контейнера папку /app и делаем её рабочей
WORKDIR /app

# Копируем файл с зависимостями и устанавливаем их
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Копируем весь остальной код приложения
COPY . .

# Команда, которая запустит приложение внутри контейнера
CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8000"]