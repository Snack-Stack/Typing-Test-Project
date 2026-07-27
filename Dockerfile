# Use an official lightweight Python image from Docker Hub
FROM python:3.11-slim

# Set the working directory inside the container
WORKDIR /app

COPY requirements.txt .

RUN pip install -r requirements.txt

# Copy the rest of your application code
COPY . .

# Specify the command to execute your script
CMD ["python", "app.py"]
