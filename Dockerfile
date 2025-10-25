FROM python:3.12-alpine
WORKDIR /usr/src/app

# Install system dependencies including netcat for database readiness check and mysql client
#RUN apk add --no-cache netcat-openbsd mysql-client

# Copy Django application
COPY . ./

# Install Python dependencies
RUN pip install --upgrade pip
RUN pip install wheel
RUN pip install --no-cache-dir -r requirements.txt

EXPOSE 8000
