# Gunakan base image Python yang ringan
FROM python:3.9-slim

# Install system dependencies (Ghostscript wajib ada)
RUN apt-get update && apt-get install -y \
    ghostscript \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

# Set working directory
WORKDIR /app

# Copy requirements dan install python dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy seluruh kode aplikasi
COPY . .

# Buat folder uploads jika belum ada
RUN mkdir -p uploads

# Expose port yang digunakan Gunicorn di dalam container
EXPOSE 5050

# Jalankan Gunicorn pada port 5050
CMD ["gunicorn", "-w", "4", "-b", "0.0.0.0:5050", "app:app"]
