FROM python:3.11

WORKDIR /app

RUN apt-get update && apt-get install -y postgresql-client && rm -rf /var/lib/apt/lists/*


COPY backend/requirements.txt /app/
RUN pip install -r /app/requirements.txt

COPY backend /app/backend

ENV PYTHONPATH=/app