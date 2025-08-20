# Use an official lightweight Python image
FROM python:3.9-slim

# Set working directory inside the container
WORKDIR /app

# Copy requirements.txt and install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy the rest of your app code
COPY . .

# Expose port 5000 (Flask default)
EXPOSE 5000

# Run the Flask app using gunicorn for production
CMD ["gunicorn", "-b", "0.0.0.0:5000", "app:app"]
