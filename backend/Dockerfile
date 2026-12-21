# Use Python 3.12 as the base image
FROM python:3.12-slim

# Set the working directory
WORKDIR /app

# Display Python logs immediately
ENV PYTHONUNBUFFERED=1

# Copy the dependencies file
COPY requirements.txt .

# Install CPU-only PyTorch
RUN pip install --no-cache-dir --timeout 180 --retries 10 torch --index-url https://download.pytorch.org/whl/cpu

# Install backend dependencies
RUN pip install --no-cache-dir --timeout 180 --retries 10 -r requirements.txt

# Copy the application files
COPY main.py rag_app.py spotify_web_app_architecture.pdf ./

# Expose the backend port
EXPOSE 8000

# Start the FastAPI application
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]