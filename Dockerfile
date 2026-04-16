FROM python:3.12-slim


ENV PYTHONDONTWRITEBYTECODE=1


ENV PYTHONUNBUFFERED=1


WORKDIR /app


RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    && rm -rf /var/lib/apt/lists/*


COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt


COPY src ./src
COPY artifacts ./artifacts
COPY README.md .
COPY tests ./tests
COPY main.py .


EXPOSE 8000


CMD ["python", "-m", "main"]