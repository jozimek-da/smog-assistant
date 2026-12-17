FROM python:3.12-slim

WORKDIR /app
COPY pyproject.toml README.md ./
COPY src ./src
COPY data/sources.yaml ./data/sources.yaml
RUN pip install --no-cache-dir .
# A regular install puts the package in site-packages, so tell it where the data lives.
ENV SMOG_ASSISTANT_DATA_DIR=/app/data

EXPOSE 8001
CMD ["uvicorn", "smog_assistant.api:app", "--host", "0.0.0.0", "--port", "8001"]
