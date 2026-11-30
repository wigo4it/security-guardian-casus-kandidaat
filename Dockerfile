FROM python:3.13-slim
WORKDIR /app
COPY app/ ./app/
USER 1000
CMD ["python", "-m", "app.main", "--input", "/data/aanvraag.json"]
