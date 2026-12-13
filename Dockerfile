# Recipe Railway follows to build and run the live website.

# Start from an official, small Python image
FROM python:3.13-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

# System tools needed to install mysqlclient (the MySQL driver)
RUN apt-get update \
    && apt-get install -y --no-install-recommends gcc pkg-config default-libmysqlclient-dev \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

# Install the Python packages first (this step is cached between deploys)
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy the project code
COPY . .

# On every start: create/update the MySQL tables, gather CSS/JS, then start the web server
CMD python manage.py migrate --noinput \
    && python manage.py collectstatic --noinput \
    && gunicorn records_system.wsgi --bind 0.0.0.0:${PORT:-8000} --workers 2
