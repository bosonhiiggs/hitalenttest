FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE 1
ENV PYTHONUNBUFFERED 1

WORKDIR /app

RUN pip install --no-cache-dir --upgrade pip poetry
RUN poetry config virtualenvs.create false --local
COPY poetry.lock pyproject.toml ./
RUN poetry install

RUN poetry show

COPY . .

CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]