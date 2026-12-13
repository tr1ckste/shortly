# Базовий образ: Debian + Python 3.12
FROM python:3.12-slim

# Усі наступні команди виконуються в /app
WORKDIR /app

# Спершу лише залежності: цей шар береться з кешу, поки requirements.txt не змінився
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Потім код — він змінюється найчастіше
COPY . .

# Не запускати застосунок від root
RUN useradd --create-home appuser
USER appuser

# Документація: застосунок слухає 8000 (порт не відкриває, лише описує)
EXPOSE 8000

# exec-форма: uvicorn стає PID 1 і отримує SIGTERM напряму
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]

