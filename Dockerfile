# Use lightweight Python 3.11 slim image for CPU-only deployment
FROM python:3.11-slim

# Install minimal runtime dependencies only (no build tools)
RUN apt-get update && apt-get install -y --no-install-recommends \
    libgomp1 \
    libglib2.0-0 \
    libgl1 \
    libsm6 \
    libxext6 \
    libxrender1 \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

# Copy requirements file
COPY requirements.txt .

# Install PaddlePaddle CPU version and other dependencies in single layer
RUN pip install --no-cache-dir \
    paddlepaddle==3.2.0 -i https://www.paddlepaddle.org.cn/packages/stable/cpu/ \
    && pip install --no-cache-dir -r requirements.txt

# Copy application code
COPY app.py .

# Create output directory for OCR results
RUN mkdir -p /app/output

# SaladCloud requires IPv6 support
CMD ["uvicorn", "app:app", "--host", "*", "--port", "8000"]