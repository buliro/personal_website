# Build stage
FROM python:3.12-alpine AS builder

# Set build arguments
ARG BUILD_DATE
ARG VERSION=2.0.0
ARG APP_VERSION

# Install build dependencies
RUN apk add --no-cache --virtual .build-deps \
    gcc \
    musl-dev \
    libffi-dev \
    openssl-dev

# Set secure build flags
ENV \
    # Disable Python bytecode generation
    PYTHONDONTWRITEBYTECODE=1 \
    # Force Python to not buffer stdout and stderr
    PYTHONUNBUFFERED=1 \
    # Set secure flags for gcc
    CFLAGS="-fstack-protector-strong -fstack-clash-protection -D_FORTIFY_SOURCE=2 -fPIE -Wformat -Werror=format-security" \
    LDFLAGS="-Wl,-z,now -Wl,-z,relro" \
    # Set secure Python flags
    PYTHONHASHSEED=random \
    # Set secure pip configuration
    PIP_NO_CACHE_DIR=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1 \
    PIP_DEFAULT_TIMEOUT=100

# Create and switch to a non-root user
RUN addgroup -S appgroup && adduser -S appuser -G appgroup -D -H

# Set the working directory
WORKDIR /usr/src/app

# Copy only the files needed for installing dependencies
COPY requirements.txt .

# Add metadata to the image
LABEL maintainer="Leroy Nazoi <nazoi@leroybuliro.ke>"
LABEL org.opencontainers.image.title="Personal Website"
LABEL org.opencontainers.image.description="Personal portfolio and blog website"
LABEL org.opencontainers.image.vendor="Leroy Nazoi"
LABEL org.opencontainers.image.source="https://github.com/buliro/personal_website"
LABEL org.opencontainers.image.licenses="MIT"
LABEL org.opencontainers.image.created="${BUILD_DATE}"
LABEL org.opencontainers.image.version="${VERSION:-2.0.0}"

# Install system dependencies including netcat for database readiness check and mysql client
#RUN apk add --no-cache netcat-openbsd mysql-client

# Copy application code with proper permissions
COPY --chown=appuser:appgroup . .

# Install Python dependencies with security optimizations
RUN pip install --no-cache-dir -r requirements.txt \
    && find /usr/local \
        \( -type d -a -name test -o -name tests \) \
        -o \( -type f -a -name '*.pyc' -o -name '*.pyo' \) \
        -exec rm -rf '{}' + \
    && find /usr/local -type f -executable -not \( -name '*tkinter*' \) -exec strip --strip-all '{}' + 2>/dev/null || true

# Final stage
FROM python:3.12-alpine

# Set environment variables
ENV \
    PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PYTHONHASHSEED=random \
    PIP_NO_CACHE_DIR=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1 \
    PIP_DEFAULT_TIMEOUT=100 \
    # Set umask for created files and directories
    UMASK=0027 \
    # Set secure path
    PATH="/home/appuser/.local/bin:$PATH"

# Install runtime dependencies
RUN apk add --no-cache \
    libstdc++ \
    && addgroup -S appgroup \
    && adduser -S appuser -G appgroup -D -h /home/appuser \
    && chmod 750 /home/appuser \
    && mkdir -p /usr/src/app \
    && chown -R appuser:appgroup /usr/src/app

# Copy only necessary files from builder
COPY --from=builder --chown=appuser:appgroup /usr/local /usr/local
COPY --from=builder --chown=appuser:appgroup /usr/src/app /usr/src/app

# Copy application code
COPY --chown=appuser:appgroup . .

# Create necessary directories with secure permissions
RUN mkdir -p /home/appuser/.cache/pip \
    && chmod -R 750 /home/appuser/.cache \
    && find /usr/src/app -type d -exec chmod 750 {} \; \
    && find /usr/src/app -type f -exec chmod 640 {} \; \
    && chmod 750 /usr/src/app/manage.py

# Ensure working directory ownership remains correct
RUN chown -R appuser:appgroup /usr/src/app

# Set the working directory ownership
WORKDIR /usr/src/app

# Switch to non-root user
USER appuser

# Expose port 8000
EXPOSE 8000
