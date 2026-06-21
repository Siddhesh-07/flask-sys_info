# Base image — slim keeps it lightweight
FROM python:3.12-slim

# Set working directory inside container
WORKDIR /app

# Copy requirements first (Docker layer caching — installs only when this changes)
COPY requirements.txt .

# Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy the rest of the app (source code)
COPY . .

# Expose port 80
EXPOSE 80

# Run the app
CMD ["python", "app.py"]
