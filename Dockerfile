FROM python:3.13-slim

LABEL Author="Dipa"
LABEL Project="Four-Service-App"

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY app.py .
COPY worker.py .

EXPOSE 5000

CMD ["python", "app.py"]
