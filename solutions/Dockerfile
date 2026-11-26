FROM python:3.13-slim

WORKDIR /app

COPY pyproject.toml uv.lock ./
RUN pip install --no-cache-dir uv && uv sync --frozen --no-dev

COPY src ./src

RUN useradd --create-home appuser
USER appuser

ENV PATH="/app/.venv/bin:$PATH"

EXPOSE 8000

# La clé Groq n'est PAS copiée dans l'image. Elle arrive au lancement :
#   docker run --env-file .env -p 8000:8000 techshop-api:final
CMD ["uvicorn", "techshop.api:app", "--host", "0.0.0.0", "--port", "8000"]
