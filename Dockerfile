# Base image
FROM python:3.10-slim

# Set working directory
WORKDIR /app

# Install dependencies for psycopg2 (postgres)
RUN apt-get update && apt-get install -y gcc libpq-dev

# Copy requirements first
COPY requirements.txt .

# Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy project code
COPY . .

# Expose Django port
EXPOSE 8000

# De# Base image
FROM python:3.10-slim

# Set working directory
WORKDIR /app

# Install dependencies for psycopg2 (Postgres)
RUN apt-get update && apt-get install -y gcc libpq-dev

# Copy requirements first
COPY requirements.txt .

# Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy project code
COPY . .

# Expose Django port
EXPOSE 8000

# Default command (docker-compose will override if needed)
CMD ["gunicorn", "stripe_app.wsgi:application", "--bind", "0.0.0.0:8000"]
ault command (docker-compose will override if needed)
CMD ["gunicorn", "stripe_app.wsgi:application", "--bind", "0.0.0.0:8000"]
