FROM python:3.11-alpine3.23

# Create a non-root user to run the application
RUN adduser -D appuser

# Add 'shadow' package, update 'appuser' user ID and group ID
RUN apk --no-cache add shadow && usermod -u 65500 appuser && groupmod -g 65500 appuser

# Remove the 'shadow' package to reduce image size
RUN apk del shadow

# Set environment variables
ENV PYTHONUNBUFFERED 1

# Install system dependencies
RUN apk add --no-cache mariadb-connector-c \
    && apk add --no-cache --virtual .build-deps mariadb-connector-c-dev gcc musl-dev \
    && apk upgrade --no-cache \
    && rm -rf /var/cache/apk/*

# Create the app directory
RUN mkdir /app
COPY . /app
WORKDIR /app

# Change ownership of directories and files
RUN chown -R appuser:appuser /app

# Copy the requirements file and install project dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt \
    && pip uninstall -y pip setuptools wheel \
    && apk del .build-deps \
    && rm -rf /root/.cache /var/cache/apk/*

# Switch to the non-root user
USER appuser

# Run the application with uvicorn
CMD ["python", "main.py"]
