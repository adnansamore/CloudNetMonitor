FROM python:3.11

# set up application root
WORKDIR /app

# install postgres client for readiness check
RUN apt-get update && apt-get install -y postgresql-client && rm -rf /var/lib/apt/lists/*

# copy and install backend dependencies
COPY backend/requirements.txt /app/backend/requirements.txt
RUN pip install -r /app/backend/requirements.txt

# copy backend source code under /app/backend
COPY backend /app/backend

# ensure parent directory is in PYTHONPATH so 'backend' package can be imported
ENV PYTHONPATH="/app"

# final working directory can stay at /app
WORKDIR /app
