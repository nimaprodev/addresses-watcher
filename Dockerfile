
# Dockerfile
FROM python:3.11-slim

# Prevent Python from writing .pyc files and buffering stdout
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

WORKDIR /app

# System deps (kept minimal; add build tools if your env requires them)
RUN apt-get update && apt-get install -y --no-install-recommends         ca-certificates         && rm -rf /var/lib/apt/lists/*

# Copy dependency list and install
COPY requirements.txt /app/requirements.txt
RUN pip install --no-cache-dir -r /app/requirements.txt

# Copy app code
COPY usdt_watcher_en.py /app/usdt_watcher_en.py
COPY run.py /app/run.py

# Default interval can be overridden via WATCH_INTERVAL env
ENV WATCH_INTERVAL=30

# Expose nothing; it's a console app
CMD ["python", "/app/run.py"]
