FROM python:3.11

WORKDIR /app/backend

COPY backend/ /app/backend
COPY data/ /app/data

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

EXPOSE 5000

CMD ["python", "main.py"]