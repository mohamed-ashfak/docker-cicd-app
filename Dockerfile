# Small, secure image for the demo app
FROM python:3.12-alpine

# Run as a non-root user (security best practice)
RUN adduser -D appuser
WORKDIR /app

COPY app.py .

USER appuser
EXPOSE 8080

# Docker will mark the container unhealthy if /health stops responding
HEALTHCHECK --interval=30s --timeout=3s --retries=3 \
  CMD wget -qO- http://127.0.0.1:8080/health || exit 1

CMD ["python3", "app.py"]
