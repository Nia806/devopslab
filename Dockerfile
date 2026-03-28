FROM python:3.10-slim

WORKDIR /app

COPY . .

ENV PYTHONUNBUFFERED=1

CMD ["python", "dockerapp.py"]