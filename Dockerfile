
FROM python:3.11-slim

WORKDIR /app

RUN apt-get update && apt-get install -y --no-install-recommends \
    curl \
    && rm -rf /var/lib/apt/lists/*


RUN pip install poetry


COPY pyproject.toml poetry.lock ./

COPY README.md ./
COPY src ./src

RUN poetry config virtualenvs.create false \
    && poetry install --no-interaction --no-ansi

COPY . .

ENV execution_mode=remote
ENV HEADLESS=true

CMD ["poetry", "run", "behave", "features"]
