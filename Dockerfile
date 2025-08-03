FROM python:3.9-slim

LABEL maintainer="you@example.com"
LABEL description="Face Attendance API with FaceNet, FastAPI, PostgreSQL"

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1
ENV DEEPFACE_HOME=/root/.deepface

# Install system dependencies (wajib untuk opencv dan deepface)
RUN apt-get update && \
    apt-get install -y --no-install-recommends \
    libglib2.0-0 \
    libsm6 \
    libxext6 \
    libxrender-dev \
    libgomp1 \
    libgl1 \
    git \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Buat direktori cache model
RUN mkdir -p $DEEPFACE_HOME/weights

COPY . .

EXPOSE 8000

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]