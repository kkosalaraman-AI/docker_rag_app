# Use Python 3.12 as the base image
FROM python:3.12-slim

# Set the working directory
WORKDIR /app

# Copy the dependencies file
COPY requirements.txt .

# Install frontend dependencies
RUN pip install --no-cache-dir --timeout 180 --retries 10 -r requirements.txt

# Copy the application file
COPY app.py .

# Expose the frontend port
EXPOSE 8501

# Start the Streamlit application
CMD ["streamlit", "run", "app.py", "--server.address=0.0.0.0", "--server.port=8501"]